from collections import defaultdict
from html import escape

import streamlit as st


def _daily_groups(rows: list[dict]) -> list[tuple[str, list[dict]]]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[row["activity_day"]].append(row)
    return [(day, sorted(entries, key=lambda entry: entry["user_id"])) for day, entries in sorted(grouped.items())]


def _bar_markup(day_index: int, entry_index: int, entry: dict, maximum: float) -> str:
    plot_height = 190
    bar_height = max(4, int((entry["calories_burned"] / maximum) * plot_height))
    x = 82 + day_index * 155 + entry_index * 34
    y = 232 - bar_height
    shade = ("#f5f5f5", "#a3a3a3", "#5f5f5f")[entry_index]
    user = escape(entry["user_id"].upper())
    calories = f"{entry['calories_burned']:.0f} kcal"
    return (
        f'<rect x="{x}" y="{y}" width="24" height="{bar_height}" fill="{shade}"><title>{user}: {calories}</title></rect>'
        f'<text x="{x + 12}" y="{y - 8}" class="fp-chart-value">{entry["calories_burned"]:.0f}</text>'
        f'<text x="{x + 12}" y="252" class="fp-chart-user">{user}</text>'
    )


def _daily_calorie_svg(rows: list[dict]) -> str:
    groups = _daily_groups(rows)
    maximum = max(row["calories_burned"] for row in rows)
    width = max(700, 82 + len(groups) * 155)
    grid = "".join(f'<line x1="66" y1="{y}" x2="{width - 24}" y2="{y}" class="fp-chart-grid" />' for y in (42, 90, 138, 186, 232))
    bars = "".join(_bar_markup(day_index, entry_index, entry, maximum) for day_index, (_, entries) in enumerate(groups) for entry_index, entry in enumerate(entries))
    labels = "".join(f'<text x="{105 + index * 155}" y="282" class="fp-chart-day">{escape(day[5:].replace("-", " / "))}</text>' for index, (day, _) in enumerate(groups))
    return (
        f'<svg class="fp-calorie-chart" viewBox="0 0 {width} 306" role="img" aria-label="Daily calories burned by user">'
        '<title>Daily calorie burn by user</title>'
        f'{grid}{bars}{labels}'
        '<text x="66" y="22" class="fp-chart-axis">KCAL · DAILY REPORTS</text>'
        '</svg>'
    )


def render_calorie_chart(rows: list[dict]) -> None:
    if not rows:
        st.info("Run the Spark batch job to create daily calorie reports.")
        return
    st.markdown(_daily_calorie_svg(rows), unsafe_allow_html=True)
