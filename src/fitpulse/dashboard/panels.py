from html import escape

import pandas as pd
import streamlit as st

from fitpulse.dashboard.charts import render_calorie_chart


def section_heading(label: str, title: str, note: str) -> None:
    st.markdown(
        f'<p class="fp-section-label">{escape(label)}</p><h2 class="fp-section-title">{escape(title)}</h2><p class="fp-section-note">{escape(note)}</p>',
        unsafe_allow_html=True,
    )


def show_timeline(rows: list[dict]) -> None:
    section_heading("Activity feed", "Last 20 activities", "The timeline reads only the fields needed for a quick review.")
    if not rows:
        st.info("This user has no activities yet.")
        return
    for row in rows:
        city = row["city"]["name"]
        occurred_at = row["occurred_at"].strftime("%d %b · %H:%M UTC")
        st.markdown(
            "<div class=\"fp-activity\">"
            f"<div><span class=\"fp-activity-label\">When</span><span class=\"fp-activity-value\">{escape(occurred_at)}</span></div>"
            f"<div><span class=\"fp-activity-label\">Session</span><span class=\"fp-activity-value\">{escape(row['workout_type'].title())}</span></div>"
            f"<div><span class=\"fp-activity-label\">Place</span><span class=\"fp-activity-value\">{escape(city)}</span></div>"
            f"<div><span class=\"fp-activity-label\">Burn</span><span class=\"fp-activity-value\">{row['calories_burned']:.0f} kcal</span></div>"
            "</div>",
            unsafe_allow_html=True,
        )


def show_calorie_chart(rows: list[dict]) -> None:
    section_heading("Spark batch output", "Daily calorie burn", "Grouped bars compare each user; brightness identifies the user and length encodes calories.")
    render_calorie_chart(rows)


def show_leaderboard(rows: list[dict]) -> None:
    section_heading("Consistency", "Activity streak leaderboard", "A streak counts consecutive local calendar days with at least one qualifying activity.")
    frame = pd.DataFrame(rows)
    if frame.empty:
        st.info("No streaks are available yet.")
        return
    frame.insert(0, "rank", range(1, len(frame) + 1))
    st.dataframe(frame, hide_index=True, width="stretch", column_config={"rank": st.column_config.NumberColumn("#", format="%d"), "streak_days": st.column_config.NumberColumn("days", format="%d")})


def show_schema_variety(rows: list[dict]) -> None:
    section_heading("Flexible records", "Schema variety", "Optional fields are shown as present or absent; the activity core remains stable.")
    frame = pd.DataFrame(rows)
    if frame.empty:
        st.info("No activity data is available.")
        return
    fields = ["activity_id", "workout_type", "duration_minutes", "gps_route", "heart_rate_bpm", "photo_uris"]
    display = frame.reindex(columns=fields)
    for field in ["gps_route", "heart_rate_bpm", "photo_uris"]:
        display[field] = display[field].notna().map({True: "Present", False: "—"})
    st.dataframe(display, hide_index=True, width="stretch")

