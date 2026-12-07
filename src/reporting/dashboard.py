"""Generate local private Markdown reports and SVG charts from observed SQLite records."""

from __future__ import annotations

from pathlib import Path

from src.analytics.queries import query_open_hypotheses, query_weight_history
from src.database.projection import reconstruct_current_profile


def render_weight_svg(points: list[dict], target_min: float = 70.0, target_max: float = 75.0) -> str:
    """Render a clean SVG chart strictly from observed weight points (no fabricated points)."""
    width, height = 640, 260
    pad_l, pad_r, pad_t, pad_b = 60, 30, 30, 45
    plot_w = width - pad_l - pad_r
    plot_h = height - pad_t - pad_b

    weights = [p["weight_kg"] for p in points] + [target_min, target_max]
    y_min = min(weights) - 2.0
    y_max = max(weights) + 2.0
    span = max(y_max - y_min, 1.0)

    def y_px(w: float) -> float:
        return pad_t + plot_h * (1.0 - (w - y_min) / span)

    t_top = y_px(target_max)
    t_bot = y_px(target_min)

    coords: list[tuple[float, float, dict]] = []
    n = len(points)
    for idx, p in enumerate(points):
        x = pad_l + (plot_w / 2 if n == 1 else (idx / (n - 1)) * plot_w)
        coords.append((x, y_px(p["weight_kg"]), p))

    polyline = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in coords)
    dots = "\n".join(
        f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#2563eb" />'
        f'<text x="{x:.1f}" y="{y - 10:.1f}" text-anchor="middle" font-size="12" fill="#1e293b">{p["weight_kg"]:.1f} kg</text>'
        f'<text x="{x:.1f}" y="{height - 15}" text-anchor="middle" font-size="11" fill="#475569">{p["observed_at"][:10]}</text>'
        for x, y, p in coords
    )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">\n'
        f'  <rect width="100%" height="100%" fill="#ffffff" />\n'
        f'  <text x="{pad_l}" y="20" font-size="14" font-weight="bold" fill="#0f172a">Observed Weight History (kg)</text>\n'
        f'  <rect x="{pad_l}" y="{t_top:.1f}" width="{plot_w}" height="{max(t_bot - t_top, 1.0):.1f}" fill="#dcfce7" opacity="0.8" />\n'
        f'  <text x="{pad_l + 6}" y="{t_top + 14:.1f}" font-size="11" fill="#166534">Target Range ({target_min:.0f}-{target_max:.0f} kg)</text>\n'
        f'  <line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t + plot_h}" stroke="#94a3b8" />\n'
        f'  <line x1="{pad_l}" y1="{pad_t + plot_h}" x2="{pad_l + plot_w}" y2="{pad_t + plot_h}" stroke="#94a3b8" />\n'
        + (f'  <polyline fill="none" stroke="#2563eb" stroke-width="2.5" points="{polyline}" />\n' if len(coords) > 1 else "")
        + f"{dots}\n</svg>\n"
    )


def generate_private_dashboard(db_path: Path | str, reports_dir: Path) -> Path:
    """Generate local private Markdown dashboard and SVG trend chart from SQLite projection."""
    reports_dir.mkdir(parents=True, exist_ok=True)
    profile = reconstruct_current_profile(db_path)
    weights = query_weight_history(db_path)
    hypotheses = query_open_hypotheses(db_path)

    svg_path = reports_dir / "weight-trend.svg"
    if weights:
        svg_path.write_text(render_weight_svg(weights), encoding="utf-8")

    latest = profile["latest_weight"]
    latest_str = f"{latest['weight_kg']} kg ({latest['observed_at'][:10]})" if latest else "N/A"
    lines = [
        "# PTCoach — Private Health Dashboard",
        "",
        "> [!NOTE] Local-Only Report",
        "> This file resides under `private/reports/` and is excluded from Git for privacy.",
        "",
        "## Current Snapshot",
        f"- **Latest Weight**: {latest_str}",
        f"- **Active Fasting Protocol**: {profile['active_fasting_protocol'] or 'None'}",
        f"- **Active Nutrition Plan**: {profile['active_nutrition_version'] or 'None'}",
        f"- **Active Workout Plan**: {profile['active_workout_version'] or 'None'}",
        "",
        "## Observed Weight Trend",
        "![Observed Weight History](weight-trend.svg)" if weights else "No weight records yet.",
        "",
        "## Open Hypotheses",
    ]
    if hypotheses:
        for h in hypotheses:
            lines.append(f"- `{h['id']}` ({h['confidence']}): {h['description']}")
    else:
        lines.append("- None.")

    dash_path = reports_dir / "dashboard.md"
    dash_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return dash_path
