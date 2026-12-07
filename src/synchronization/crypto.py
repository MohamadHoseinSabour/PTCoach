"""Client-side AES-256-GCM encrypted backup and restore for private health data."""

from __future__ import annotations

import hashlib
import io
import os
import secrets
import tarfile
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

MAGIC_HEADER = b"PTCOACH_ENC_V1\x00\x00"  # 16 bytes
SALT_LEN = 16
NONCE_LEN = 12


def generate_external_key(key_path: Path) -> Path:
    """Generate a high-entropy passphrase/key file outside the repository."""
    key_path = key_path.expanduser().resolve()
    key_path.parent.mkdir(parents=True, exist_ok=True)
    if not key_path.exists():
        key_path.write_text(secrets.token_urlsafe(48) + "\n", encoding="utf-8")
    return key_path


def _derive_key(secret_text: str, salt: bytes) -> bytes:
    kdf = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1)
    return kdf.derive(secret_text.encode("utf-8"))


def _read_secret(key_path: Path) -> str:
    resolved = key_path.expanduser().resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"Encryption key file not found outside repo: {resolved}")
    secret = resolved.read_text(encoding="utf-8").strip()
    if len(secret) < 16:
        raise ValueError("Encryption key/passphrase must be at least 16 characters.")
    return secret


def encrypt_directory_to_backup(
    source_dir: Path,
    output_file: Path,
    key_path: Path,
    exclude_sqlite: bool = True,
) -> dict[str, str]:
    """Archive canonical private files and encrypt with AES-256-GCM before upload."""
    if not source_dir.is_dir():
        raise FileNotFoundError(f"Source directory does not exist: {source_dir}")

    secret = _read_secret(key_path)
    buf = io.BytesIO()
    file_count = 0
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        for item in sorted(source_dir.rglob("*")):
            if item.is_dir():
                continue
            rel = item.relative_to(source_dir)
            if exclude_sqlite and item.suffix in {".sqlite", ".sqlite3", ".db"}:
                continue
            tar.add(item, arcname=rel.as_posix())
            file_count += 1

    plaintext = buf.getvalue()
    salt = os.urandom(SALT_LEN)
    nonce = os.urandom(NONCE_LEN)
    key = _derive_key(secret, salt)
    ciphertext = AESGCM(key).encrypt(nonce, plaintext, MAGIC_HEADER)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    blob = MAGIC_HEADER + salt + nonce + ciphertext
    output_file.write_bytes(blob)

    return {
        "backup_file": str(output_file),
        "files_archived": str(file_count),
        "sha256": hashlib.sha256(blob).hexdigest(),
    }


def decrypt_backup_to_directory(backup_file: Path, target_dir: Path, key_path: Path) -> int:
    """Decrypt a PTCOACH_ENC_V1 backup archive into target_dir safely (path-traversal guarded)."""
    blob = backup_file.read_bytes()
    if not blob.startswith(MAGIC_HEADER):
        raise ValueError("Invalid encrypted backup header.")

    offset = len(MAGIC_HEADER)
    salt = blob[offset : offset + SALT_LEN]
    offset += SALT_LEN
    nonce = blob[offset : offset + NONCE_LEN]
    offset += NONCE_LEN
    ciphertext = blob[offset:]

    secret = _read_secret(key_path)
    key = _derive_key(secret, salt)
    plaintext = AESGCM(key).decrypt(nonce, ciphertext, MAGIC_HEADER)

    target_dir.mkdir(parents=True, exist_ok=True)
    resolved_target = target_dir.resolve()
    restored = 0
    with tarfile.open(fileobj=io.BytesIO(plaintext), mode="r:gz") as tar:
        for member in tar.getmembers():
            dest = (resolved_target / member.name).resolve()
            if not str(dest).startswith(str(resolved_target)):
                raise ValueError(f"Unsafe path traversal in backup archive: {member.name}")
            if member.isdir():
                dest.mkdir(parents=True, exist_ok=True)
            elif member.isfile():
                dest.parent.mkdir(parents=True, exist_ok=True)
                extracted = tar.extractfile(member)
                if extracted is not None:
                    dest.write_bytes(extracted.read())
                    restored += 1
    return restored
