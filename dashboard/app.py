
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="SHOTWISE",
    page_icon="🏀",
    layout="wide"
)

# Load analytical results
ARTIFACTS = Path(__file__).resolve().parents[1] / "artifacts"

@st.cache_data
def load_data(filename):
    return pd.read_csv(ARTIFACTS / filename)

baseline = load_data("baseline_shot_allocation.csv")
coefficients = load_data("expected_scoring_coefficients.csv")
predictions = load_data("gsw_shot_predictions.csv")
scenarios = load_data("scenario_summary.csv")
oos = load_data("oos_zone_summary.csv")

BLUE = "#1D428A"
GOLD = "#FFC72C"

# Dashboard header
st.title("🏀 SHOTWISE")
st.subheader("Golden State Warriors | Offensive Decision Support")

st.markdown(
    "Predicting basketball shot success and optimizing "
    "offensive shot selection through enterprise analytics."
)

historical = scenarios.loc[
    scenarios["Scenario"] == "Historical Baseline"
].iloc[0]

moderate = scenarios.loc[
    scenarios["Scenario"] == "Moderate"
].iloc[0]

# Executive KPIs
k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "Historical Baseline",
    f"{historical['Expected_Points']:.2f}"
)

k2.metric(
    "Recommended Strategy",
    f"{moderate['Expected_Points']:.2f}"
)

k3.metric(
    "Estimated Improvement",
    f"+{moderate['Relative_Improvement_Pct']:.2f}%"
)

k4.metric(
    "Evaluation Shots",
    f"{len(predictions):,}"
)

st.caption(
    "Scoring metrics represent expected field goal "
    "points per 100 attempts."
)

# Analytics navigation
tab1, tab2, tab3 = st.tabs([
    "Descriptive Analytics",
    "Predictive Analytics",
    "Prescriptive Analytics"
])

# DESCRIPTIVE ANALYTICS
with tab1:
    st.header("Historical Shot Performance")
    st.caption("Development seasons: 2022/2023–2023/2024")

    c1, c2 = st.columns(2)

    with c1:
        fig = px.bar(
            baseline,
            x="Attempts_Per_100",
            y="SHOT_ZONE_BASIC",
            orientation="h",
            title="Historical Shot Distribution",
            labels={
                "Attempts_Per_100": "Attempts per 100 FGA",
                "SHOT_ZONE_BASIC": "Shot Zone"
            },
            color_discrete_sequence=[BLUE]
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = px.bar(
            baseline,
            x="Historical_PPS",
            y="SHOT_ZONE_BASIC",
            orientation="h",
            title="Historical Scoring Productivity",
            labels={
                "Historical_PPS": "Points per Shot",
                "SHOT_ZONE_BASIC": "Shot Zone"
            },
            color_discrete_sequence=[GOLD]
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        "**Business implication:** Shot volume and scoring "
        "productivity should be evaluated together to identify "
        "potential allocation improvements."
    )

# PREDICTIVE ANALYTICS
with tab2:
    st.header("Shot Success Prediction")
    st.caption("Independent evaluation season: 2024/2025")

    players = ["All Players"] + sorted(
        predictions["PLAYER_NAME"].dropna().unique().tolist()
    )

    player = st.selectbox("Select Player", players)

    zones = ["All Zones"] + sorted(
        predictions["SHOT_ZONE_BASIC"].dropna().unique().tolist()
    )

    zone = st.selectbox("Select Shot Zone", zones)

    filtered = predictions.copy()

    if player != "All Players":
        filtered = filtered[
            filtered["PLAYER_NAME"] == player
        ]

    if zone != "All Zones":
        filtered = filtered[
            filtered["SHOT_ZONE_BASIC"] == zone
        ]

    if filtered.empty:
        st.warning("No shots available for this selection.")
    else:
        p1, p2, p3 = st.columns(3)

        p1.metric("Shot Attempts", f"{len(filtered):,}")

        p2.metric(
            "Actual FG%",
            f"{filtered['SHOT_MADE_FLAG'].mean():.2%}"
        )

        p3.metric(
            "Mean Predicted Probability",
            f"{filtered['PREDICTED_PROBABILITY'].mean():.2%}"
        )

        fig = px.scatter(
            filtered,
            x="LOC_X",
            y="LOC_Y",
            color="PREDICTED_PROBABILITY",
            color_continuous_scale="Viridis",
            range_color=[0, 1],
            hover_data=[
                "PLAYER_NAME",
                "SHOT_ZONE_BASIC",
                "SHOT_DISTANCE",
                "EXPECTED_POINTS"
            ],
            title="Shot Location and Predicted Success Probability",
            labels={
                "LOC_X": "Court X Coordinate",
                "LOC_Y": "Court Y Coordinate",
                "PREDICTED_PROBABILITY": "Probability"
            }
        )

        fig.update_yaxes(
            scaleanchor="x",
            scaleratio=1
        )

        st.plotly_chart(fig, use_container_width=True)

        comparison = filtered.groupby(
            "SHOT_ZONE_BASIC", as_index=False
        ).agg(
            Actual_Points=("ACTUAL_POINTS", "sum"),
            Expected_Points=("EXPECTED_POINTS", "sum"),
            Attempts=("SHOT_MADE_FLAG", "size")
        )

        comparison["Actual PPS"] = (
            comparison["Actual_Points"] / comparison["Attempts"]
        )

        comparison["Expected PPS"] = (
            comparison["Expected_Points"] / comparison["Attempts"]
        )

        fig = px.bar(
            comparison,
            x="SHOT_ZONE_BASIC",
            y=["Actual PPS", "Expected PPS"],
            barmode="group",
            title="Actual vs Model-Based Scoring",
            labels={
                "SHOT_ZONE_BASIC": "Shot Zone",
                "value": "Points per Shot",
                "variable": "Metric"
            },
            color_discrete_sequence=[BLUE, GOLD]
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        "**Business implication:** Predicted shot probabilities "
        "provide a quantitative estimate of scoring opportunities."
    )

# PRESCRIPTIVE ANALYTICS
with tab3:
    st.header("Offensive Shot Allocation Optimization")

    fig = px.bar(
        scenarios,
        x="Scenario",
        y="Expected_Points",
        color="Scenario",
        text_auto=".2f",
        title="Expected Scoring by Optimization Scenario",
        labels={
            "Expected_Points": "Expected Points per 100 FGA"
        },
        color_discrete_map={
            "Historical Baseline": "#9CA3AF",
            "Conservative": "#7495C5",
            "Moderate": GOLD,
            "Aggressive": BLUE
        }
    )

    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    selected = st.selectbox(
        "Explore Optimization Scenario",
        scenarios["Scenario"].tolist(),
        index=scenarios["Scenario"].tolist().index("Moderate")
    )

    result = scenarios.loc[
        scenarios["Scenario"] == selected
    ].iloc[0]

    s1, s2, s3 = st.columns(3)

    s1.metric(
        "Expected Points / 100 FGA",
        f"{result['Expected_Points']:.2f}"
    )

    s2.metric(
        "Relative Improvement",
        f"{result['Relative_Improvement_Pct']:+.2f}%"
    )

    s3.metric(
        "Reallocated Attempts / 100",
        f"{result['Reallocated_Attempts']:.2f}"
    )

    fig = px.bar(
        coefficients,
        x="SHOT_ZONE_BASIC",
        y="Expected_PPS",
        title="Development Expected Scoring by Shot Zone",
        labels={
            "SHOT_ZONE_BASIC": "Shot Zone",
            "Expected_PPS": "Expected Points per Shot"
        },
        color_discrete_sequence=[BLUE]
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Out-of-Sample Evaluation")

    fig = px.bar(
        oos,
        x="SHOT_ZONE_BASIC",
        y=["Development_Expected_PPS", "Expected_PPS"],
        barmode="group",
        title="Development vs Evaluation Season",
        labels={
            "SHOT_ZONE_BASIC": "Shot Zone",
            "value": "Expected Points per Shot",
            "variable": "Period"
        },
        color_discrete_sequence=[BLUE, GOLD]
    )

    st.plotly_chart(fig, use_container_width=True)

    st.success(
        "Recommended Strategy: Moderate Scenario"
    )

    st.markdown(
        f"The Moderate Scenario reallocates approximately "
        f"{moderate['Reallocated_Attempts']:.0f} attempts per "
        f"100 field goal attempts and produces an estimated "
        f"{moderate['Relative_Improvement_Pct']:.2f}% scoring "
        f"improvement during development-period optimization."
    )

    st.markdown(
        "Independent 2024/2025 evaluation reported an "
        "estimated 1.9620% improvement relative to the "
        "historical baseline allocation."
    )

    st.caption(
        "These results are model-based estimates, not "
        "guaranteed or causally established improvements "
        "in actual basketball performance."
    )

st.divider()
st.caption(
    "SHOTWISE | Enterprise Analytics Final Project"
)
