import streamlit as st


def apply_black_theme() -> None:
    st.markdown(
        """
        <style>
        :root {
          --fp-bg: #000000;
          --fp-surface: #0a0a0a;
          --fp-surface-raised: #111111;
          --fp-rule: #292929;
          --fp-text: #f5f5f5;
          --fp-muted: #a3a3a3;
          --fp-faint: #6b6b6b;
        }
        .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"], [data-testid="stSidebar"] {
          background: var(--fp-bg);
          color: var(--fp-text);
        }
        .block-container { max-width: 1440px; padding: 2.5rem 2rem 4rem; }
        [data-testid="stSidebar"] { border-right: 1px solid var(--fp-rule); }
        [data-testid="stSidebar"] > div:first-child { background: var(--fp-bg); }
        h1, h2, h3, p, span, label { color: var(--fp-text); }
        [data-testid="stMetric"] {
          background: var(--fp-surface);
          border: 1px solid var(--fp-rule);
          border-radius: 0;
          padding: 1rem;
        }
        [data-testid="stMetricLabel"] { color: var(--fp-muted); font-size: .75rem; letter-spacing: .1em; text-transform: uppercase; }
        [data-testid="stMetricValue"] { color: var(--fp-text); font-size: 1.7rem; }
        [data-testid="stDataFrame"], [data-testid="stTable"] { border: 1px solid var(--fp-rule); }
        [data-testid="stSelectbox"] > div > div { background: var(--fp-surface); border-color: var(--fp-rule); border-radius: 0; }
        [data-testid="stAlert"] { background: var(--fp-surface); color: var(--fp-text); border: 1px solid var(--fp-rule); border-radius: 0; }
        .fp-eyebrow { color: var(--fp-muted); font-size: .75rem; font-weight: 700; letter-spacing: .14em; margin-bottom: .6rem; text-transform: uppercase; }
        .fp-title { color: var(--fp-text); font-size: clamp(2.2rem, 5vw, 4.6rem); font-weight: 800; letter-spacing: -.06em; line-height: .95; margin: 0; }
        .fp-subtitle { color: var(--fp-muted); font-size: 1rem; margin: .9rem 0 0; max-width: 42rem; }
        .fp-rule { border: 0; border-top: 1px solid var(--fp-rule); margin: 2rem 0 1.5rem; }
        .fp-section-label { color: var(--fp-muted); font-size: .75rem; font-weight: 700; letter-spacing: .12em; margin: 0 0 .5rem; text-transform: uppercase; }
        .fp-section-title { color: var(--fp-text); font-size: 1.25rem; font-weight: 700; letter-spacing: -.02em; margin: 0 0 .25rem; }
        .fp-section-note { color: var(--fp-muted); font-size: .875rem; margin: 0 0 1rem; }
        .fp-activity { border-top: 1px solid var(--fp-rule); display: grid; gap: .75rem; grid-template-columns: minmax(7rem, .8fr) 1.2fr .7fr .8fr; padding: .9rem 0; }
        .fp-activity:last-child { border-bottom: 1px solid var(--fp-rule); }
        .fp-activity-label { color: var(--fp-faint); font-size: .7rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }
        .fp-activity-value { color: var(--fp-text); display: block; font-size: .95rem; margin-top: .18rem; }
        .fp-kicker { color: var(--fp-muted); font-size: .75rem; letter-spacing: .08em; text-transform: uppercase; }
        .fp-calorie-chart { display: block; height: auto; max-width: 100%; overflow: visible; width: 100%; }
        .fp-calorie-chart text { font-family: sans-serif; text-anchor: middle; }
        .fp-chart-grid { stroke: var(--fp-rule); stroke-width: 1; }
        .fp-chart-axis { fill: var(--fp-muted); font-size: 10px; font-weight: 700; letter-spacing: .12em; text-anchor: start !important; }
        .fp-chart-value { fill: var(--fp-text); font-size: 10px; font-weight: 700; }
        .fp-chart-user { fill: var(--fp-faint); font-size: 9px; font-weight: 700; letter-spacing: .04em; }
        .fp-chart-day { fill: var(--fp-muted); font-size: 11px; font-weight: 700; letter-spacing: .04em; }
        @media (max-width: 700px) {
          .block-container { padding: 1.5rem 1rem 3rem; }
          .fp-activity { grid-template-columns: 1fr 1fr; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
