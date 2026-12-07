"""Generate local private Markdown & RTL Persian HTML dashboards from observed SQLite records."""

from __future__ import annotations

import html
from pathlib import Path
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.analytics.queries import query_open_hypotheses, query_weight_history
from src.database.models import (
    BodyMeasurement,
    FastingProtocol,
    NutritionPlanVersion,
    WorkoutPlanVersion,
)
from src.database.projection import create_sqlite_engine, reconstruct_current_profile


def render_weight_svg(points: list[dict], target_min: float = 70.0, target_max: float = 75.0) -> str:
    """Render a clean SVG chart strictly from observed weight points (no fabricated points)."""
    width, height = 680, 260
    pad_l, pad_r, pad_t, pad_b = 60, 30, 32, 45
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
        f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="#2563eb" />'
        f'<text x="{x:.1f}" y="{y - 10:.1f}" text-anchor="middle" font-size="12" font-weight="600" fill="#1e293b">{p["weight_kg"]:.1f} kg</text>'
        f'<text x="{x:.1f}" y="{height - 15}" text-anchor="middle" font-size="11" fill="#475569">{html.escape(p["observed_at"][:10])}</text>'
        for x, y, p in coords
    )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">\n'
        f'  <rect width="100%" height="100%" rx="12" fill="#f8fafc" />\n'
        f'  <text x="{pad_l}" y="22" font-size="13" font-weight="bold" fill="#0f172a">Observed Weight History (kg)</text>\n'
        f'  <rect x="{pad_l}" y="{t_top:.1f}" width="{plot_w}" height="{max(t_bot - t_top, 1.0):.1f}" fill="#dcfce7" opacity="0.85" />\n'
        f'  <text x="{pad_l + 6}" y="{t_top + 14:.1f}" font-size="11" fill="#166534">Target Range ({target_min:.0f}-{target_max:.0f} kg)</text>\n'
        f'  <line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t + plot_h}" stroke="#94a3b8" />\n'
        f'  <line x1="{pad_l}" y1="{pad_t + plot_h}" x2="{pad_l + plot_w}" y2="{pad_t + plot_h}" stroke="#94a3b8" />\n'
        + (f'  <polyline fill="none" stroke="#2563eb" stroke-width="2.5" points="{polyline}" />\n' if len(coords) > 1 else "")
        + f"{dots}\n</svg>\n"
    )


def _load_active_details(db_path: Path | str) -> dict[str, Any]:
    """Load latest active nutrition, fasting, workout, and body measurement rows from SQLite."""
    engine = create_sqlite_engine(db_path)
    with Session(engine) as session:
        np_row = (
            session.execute(
                select(NutritionPlanVersion)
                .where(NutritionPlanVersion.effective_until.is_(None))
                .order_by(NutritionPlanVersion.version_number.desc())
            )
            .scalars()
            .first()
        )
        fp_row = (
            session.execute(
                select(FastingProtocol)
                .where(FastingProtocol.effective_until.is_(None))
                .order_by(FastingProtocol.version_number.desc())
            )
            .scalars()
            .first()
        )
        wp_row = (
            session.execute(
                select(WorkoutPlanVersion)
                .where(WorkoutPlanVersion.effective_until.is_(None))
                .order_by(WorkoutPlanVersion.version_number.desc())
            )
            .scalars()
            .first()
        )
        waist_row = (
            session.execute(
                select(BodyMeasurement)
                .where(BodyMeasurement.measurement_type == "waist", BodyMeasurement.is_superseded.is_(False))
                .order_by(BodyMeasurement.observed_at.desc())
            )
            .scalars()
            .first()
        )
        return {"nutrition": np_row, "fasting": fp_row, "workout": wp_row, "waist": waist_row}


def _render_html_dashboard(
    profile: dict[str, Any],
    details: dict[str, Any],
    weights: list[dict],
    hypotheses: list[dict],
    svg_markup: str,
) -> str:
    """Build a self-contained RTL Persian HTML dashboard with smooth-scroll buttons."""
    latest = profile["latest_weight"]
    w_str = f"{latest['weight_kg']:.1f} kg ({latest['observed_at'][:10]})" if latest else "ثبت نشده"
    waist_row = details["waist"]
    waist_str = f"{waist_row.value_cm:.1f} cm" if waist_row else "ثبت نشده"

    np_row = details["nutrition"]
    fp_row = details["fasting"]
    wp_row = details["workout"]

    if np_row:
        nutrition_html = (
            f"<p><strong>نسخه فعال:</strong> {html.escape(np_row.id)} "
            f"(هدف میانگین هفتگی: {np_row.daily_calories_kcal:.0f} kcal | "
            f"پروتئین {np_row.protein_g:.0f}g | چربی {np_row.fat_g:.0f}g | کربوهیدرات {np_row.carbs_g:.0f}g)</p>"
            f"<p><strong>توضیح نسخه:</strong> {html.escape(np_row.change_reason or '')}</p>"
        )
    else:
        nutrition_html = "<p>هنوز برنامه غذایی فعالی ثبت نشده است.</p>"

    fasting_html = (
        f"<p><strong>پروتکل فستینگ فعال:</strong> {html.escape(fp_row.protocol_name)} "
        f"({fp_row.eating_window_start or '?'} تا {fp_row.eating_window_end or '?'})</p>"
        if fp_row
        else "<p>پروتکل فستینگ ثبت نشده است.</p>"
    )

    if wp_row and wp_row.exercises_json:
        rows_html = []
        for ex in wp_row.exercises_json:
            rows_html.append(
                "<tr>"
                f"<td>{html.escape(str(ex.get('session', '-')))}</td>"
                f"<td>{html.escape(str(ex.get('name', '')))}</td>"
                f"<td>{html.escape(str(ex.get('target_muscles', '')))}</td>"
                f"<td>{html.escape(str(ex.get('sets', '')))} × {html.escape(str(ex.get('reps_or_duration', '')))}</td>"
                f"<td>{html.escape(str(ex.get('rest_seconds', '-')))} ثانیه</td>"
                f"<td>RPE {html.escape(str(ex.get('target_rpe', '-')))}</td>"
                "</tr>"
            )
        workout_html = (
            f"<p><strong>نسخه فعال:</strong> {html.escape(wp_row.id)} ({wp_row.days_per_week} جلسه در هفته)</p>"
            "<table><thead><tr><th>جلسه</th><th>حرکت</th><th>عضلات هدف</th><th>ست × تکرار</th><th>استراحت</th><th>شدت</th></tr></thead>"
            f"<tbody>{''.join(rows_html)}</tbody></table>"
        )
    else:
        workout_html = "<p>هنوز برنامه تمرینی فعالی ثبت نشده است.</p>"

    hyp_items = "".join(
        f"<li><code>{html.escape(h['id'])}</code> ({html.escape(h['confidence'])}): {html.escape(h['description'])}</li>"
        for h in hypotheses
    ) or "<li>موردی ثبت نشده است.</li>"

    return f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>PTCoach — داشبورد شخصی سلامت و تمرین</title>
  <style>
    :root {{ --bg: #0f172a; --card: #1e293b; --text: #f8fafc; --muted: #94a3b8; --accent: #38bdf8; --border: #334155; }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{ margin: 0; font-family: Tahoma, Vazirmatn, Segoe UI, sans-serif; background: var(--bg); color: var(--text); line-height: 1.75; }}
    .nav {{ position: sticky; top: 0; z-index: 20; background: rgba(15, 23, 42, 0.94); backdrop-filter: blur(8px); border-bottom: 1px solid var(--border); padding: 12px 16px; display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; }}
    .nav button {{ background: #1d4ed8; color: #fff; border: none; border-radius: 999px; padding: 8px 16px; font-size: 13px; cursor: pointer; font-family: inherit; transition: background 0.15s; }}
    .nav button:hover {{ background: #2563eb; }}
    .container {{ max-width: 960px; margin: 24px auto; padding: 0 16px 48px; }}
    .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 20px 24px; margin-bottom: 20px; scroll-margin-top: 72px; }}
    h1, h2 {{ margin-top: 0; color: var(--accent); }}
    .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; }}
    .stat {{ background: #0f172a; border: 1px solid var(--border); border-radius: 10px; padding: 12px; }}
    .stat small {{ display: block; color: var(--muted); }}
    .stat strong {{ font-size: 18px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 14px; }}
    th, td {{ border-bottom: 1px solid var(--border); padding: 8px 10px; text-align: right; }}
    th {{ color: var(--accent); }}
    .chart-wrap {{ background: #fff; border-radius: 12px; padding: 8px; overflow-x: auto; }}
    .note {{ border-right: 4px solid #22c55e; padding: 8px 12px; background: rgba(34, 197, 94, 0.08); border-radius: 6px; font-size: 13px; }}
  </style>
</head>
<body>
  <nav class="nav">
    <button onclick="document.getElementById('overview').scrollIntoView({{behavior:'smooth'}})">📌 خلاصه وضعیت</button>
    <button onclick="document.getElementById('nutrition').scrollIntoView({{behavior:'smooth'}})">🍽️ برنامه غذایی و فستینگ</button>
    <button onclick="document.getElementById('workout').scrollIntoView({{behavior:'smooth'}})">🏋️ برنامه باشگاه</button>
    <button onclick="document.getElementById('chart').scrollIntoView({{behavior:'smooth'}})">📈 نمودار تغییرات وزن</button>
    <button onclick="document.getElementById('hypotheses').scrollIntoView({{behavior:'smooth'}})">🔬 فرضیه‌های استپ و ایمنی</button>
  </nav>
  <main class="container">
    <section id="overview" class="card">
      <h1>PTCoach — داشبورد محلی و خصوصی شما</h1>
      <p class="note">این گزارش کاملاً محلی در <code>private/reports/</code> نگهداری می‌شود و برای حفظ حریم خصوصی به گیت‌هاب ارسال نمی‌شود.</p>
      <div class="stats">
        <div class="stat"><small>آخرین وزن ثبت‌شده</small><strong>{html.escape(w_str)}</strong></div>
        <div class="stat"><small>دور کمر ثبت‌شده</small><strong>{html.escape(waist_str)}</strong></div>
        <div class="stat"><small>برنامه غذایی فعال</small><strong>{html.escape(profile['active_nutrition_version'] or 'ندارد')}</strong></div>
        <div class="stat"><small>برنامه تمرین فعال</small><strong>{html.escape(profile['active_workout_version'] or 'ندارد')}</strong></div>
      </div>
    </section>

    <section id="nutrition" class="card">
      <h2>🍽️ برنامه غذایی و فستینگ</h2>
      {fasting_html}
      {nutrition_html}
      <ul>
        <li><strong>صبحانه قابل‌کنترل:</strong> ۳–۴ تخم‌مرغ (یا ۲ تخم‌مرغ + پنیر کم‌چرب/عدسی) + ۱–۱.۵ کف دست نان + سبزیجات + ۱ میوه دارای ویتامین C.</li>
        <li><strong>ناهار خانوادگی:</strong> ۶–۸ قاشق برنج (در غذاهای چرب ۵–۶ قاشق) + روی غذاهای بدون گوشت مثل استانبولی حتماً ۱ پیاله ماست یونانی/چکیده یا ۲ تخم‌مرغ آب‌پز یا ۱ تن ماهی اضافه کنید؛ روغن ته خورش را نکشید.</li>
        <li><strong>میان‌وعده/شام سبک:</strong> ماست یونانی/چکیده + ۱ مشت کوچک مغز و ۱–۲ خرما، یا ساندویچ ساده مرغ/تن ماهی/تخم‌مرغ.</li>
        <li><strong>قانون ۱ وعده بیرون در هفته (پیتزا/رستوران):</strong> فقط همان وعده آزاد باشد؛ صبح و ظهر همان روز سبک و پُرپروتئین بماند.</li>
        <li><strong>چای و قرص آهن:</strong> بین نوشیدن چای/اسپرسو با غذا و قرص آهن ۱ تا ۲ ساعت فاصله بگذارید.</li>
      </ul>
    </section>

    <section id="workout" class="card">
      <h2>🏋️ برنامه بدنسازی ۳ روز در هفته (Full Body A/B)</h2>
      {workout_html}
      <p class="note">هفته اول کالیبراسیون است (RPE ~7). پس از ۲ جلسه متوالی در سقف تکرار، بالاتنه +۲.۵ kg و پایین‌تنه +۵ kg اضافه کنید. در صورت کوچک‌ترین سرگیجه تمرین را متوقف کنید.</p>
    </section>

    <section id="chart" class="card">
      <h2>📈 نمودار واقعی تغییرات وزن</h2>
      <div class="chart-wrap">{svg_markup if weights else '<p>داده‌ای ثبت نشده است.</p>'}</div>
    </section>

    <section id="hypotheses" class="card">
      <h2>🔬 فرضیه‌های فعال و پایش</h2>
      <ul>{hyp_items}</ul>
    </section>
  </main>
</body>
</html>
"""


def generate_private_dashboard(db_path: Path | str, reports_dir: Path) -> Path:
    """Generate local private Persian Markdown & HTML dashboards and SVG trend chart."""
    reports_dir.mkdir(parents=True, exist_ok=True)
    profile = reconstruct_current_profile(db_path)
    details = _load_active_details(db_path)
    weights = query_weight_history(db_path)
    hypotheses = query_open_hypotheses(db_path)

    svg_path = reports_dir / "weight-trend.svg"
    svg_markup = render_weight_svg(weights) if weights else ""
    if weights:
        svg_path.write_text(svg_markup, encoding="utf-8")

    latest = profile["latest_weight"]
    latest_str = f"{latest['weight_kg']} kg ({latest['observed_at'][:10]})" if latest else "ثبت نشده"
    lines = [
        "# داشبورد خصوصی PTCoach",
        "",
        "[📌 خلاصه وضعیت](#خلاصه-وضعیت) | [🍽️ برنامه غذایی](#برنامه-غذایی-و-فستینگ) | [🏋️ برنامه باشگاه](#برنامه-باشگاه) | [📈 نمودار وزن](#نمودار-تغییرات-وزن) | [🔬 فرضیه‌ها](#فرضیه‌های-فعال)",
        "",
        "> [!NOTE] گزارش کاملاً محلی",
        "> این فایل در `private/reports/` قرار دارد و برای حفظ حریم خصوصی وارد Git نمی‌شود. برای نسخه دکمه‌دار و اسکرول نرم، فایل `dashboard.html` را در مرورگر باز کنید.",
        "",
        "## خلاصه وضعیت",
        f"- **آخرین وزن**: {latest_str}",
        f"- **فستینگ فعال**: {profile['active_fasting_protocol'] or 'ندارد'}",
        f"- **برنامه غذایی فعال**: {profile['active_nutrition_version'] or 'ندارد'}",
        f"- **برنامه باشگاه فعال**: {profile['active_workout_version'] or 'ندارد'}",
        "",
        "## برنامه غذایی و فستینگ",
        "- صبحانه پُرپروتئین (۳–۴ تخم‌مرغ یا پنیر+تخم‌مرغ + نان + میوه) با فاصله ۱–۲ ساعته چای از غذا/قرص آهن.",
        "- ناهار خانوادگی: روی غذاهای کم‌پروتئین (مثل استانبولی) حتماً کمک‌پروتئین (ماست چکیده/یونانی، ۲ تخم‌مرغ آب‌پز یا تن ماهی) اضافه کنید؛ روغن ته خورش را نکشید.",
        "- شام سبک/میان‌وعده پُرپروتئین و قانون ۱ وعده بیرون (پیتزا/رستوران) در هفته با سبک نگه داشتن صبح و ظهر همان روز.",
        "",
        "## برنامه باشگاه",
    ]
    wp_row = details["workout"]
    if wp_row and wp_row.exercises_json:
        lines.append("| جلسه | حرکت | عضلات هدف | ست × تکرار | استراحت | شدت |")
        lines.append("|---|---|---|---|---|---|")
        for ex in wp_row.exercises_json:
            lines.append(
                f"| {ex.get('session', '-')} | {ex.get('name', '')} | {ex.get('target_muscles', '')} | "
                f"{ex.get('sets', '')} × {ex.get('reps_or_duration', '')} | {ex.get('rest_seconds', '-')}s | RPE {ex.get('target_rpe', '-')} |"
            )
    else:
        lines.append("- برنامه تمرینی فعال ثبت نشده است.")

    lines.extend(["", "## نمودار تغییرات وزن"])
    lines.append("![Observed Weight History](weight-trend.svg)" if weights else "داده‌ای ثبت نشده است.")
    lines.extend(["", "## فرضیه‌های فعال"])
    if hypotheses:
        for h in hypotheses:
            lines.append(f"- `{h['id']}` ({h['confidence']}): {h['description']}")
    else:
        lines.append("- موردی ثبت نشده است.")

    dash_md = reports_dir / "dashboard.md"
    dash_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    dash_html = reports_dir / "dashboard.html"
    dash_html.write_text(_render_html_dashboard(profile, details, weights, hypotheses, svg_markup), encoding="utf-8")
    return dash_md
