from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import streamlit as st

from fitpulse.config import load_settings
from fitpulse.dashboard.data import activity_repository, report_repository, streak_repository
from fitpulse.dashboard.metrics import activity_summary, user_streak
from fitpulse.dashboard.panels import show_calorie_chart, show_leaderboard, show_schema_variety, show_timeline
from fitpulse.dashboard.theme import apply_black_theme
from fitpulse.database import create_client, get_database


@st.cache_resource
def get_live_database():
    settings = load_settings()
    client = create_client(settings)
    return get_database(client, settings)


def render_dashboard() -> None:
    database = get_live_database()
    activities = activity_repository(database)
    user_ids = activities.list_user_ids()
    if not user_ids:
        st.info("Run the seed script to load the demonstration data.")
        return
    with st.sidebar:
        st.markdown("<p class='fp-eyebrow'>FitPulse</p>", unsafe_allow_html=True)
        selected_user = st.selectbox("Review user", user_ids, help="Changes the activity timeline and schema view.")
        st.caption("MongoDB live data · Spark batch reporting")
    all_summaries = activities.all_summaries()
    streaks = streak_repository(database).leaderboard()
    summary = activity_summary(all_summaries, selected_user)
    st.markdown("<p class='fp-eyebrow'>Fitness intelligence / live database</p><h1 class='fp-title'>Move with<br>clarity.</h1><p class='fp-subtitle'>A focused review of activity, energy, consistency, and schema flexibility for the selected athlete.</p><hr class='fp-rule'>", unsafe_allow_html=True)
    metrics = st.columns(4)
    metrics[0].metric("Selected user", selected_user.upper())
    metrics[1].metric("Activities", summary["activities"])
    metrics[2].metric("Calories logged", f"{summary['calories']:,}")
    metrics[3].metric("Current streak", f"{user_streak(streaks, selected_user)} days")
    st.markdown("<hr class='fp-rule'>", unsafe_allow_html=True)
    show_timeline(activities.recent_for_user(selected_user))
    st.markdown("<hr class='fp-rule'>", unsafe_allow_html=True)
    left, right = st.columns((1.5, 1))
    with left:
        show_calorie_chart(report_repository(database).list_reports())
    with right:
        show_leaderboard(streaks)
    st.markdown("<hr class='fp-rule'>", unsafe_allow_html=True)
    show_schema_variety(activities.schema_samples_for_user(selected_user))


def main() -> None:
    st.set_page_config(page_title="FitPulse", page_icon="🏃", layout="wide")
    apply_black_theme()
    render_dashboard()


if __name__ == "__main__":
    main()

