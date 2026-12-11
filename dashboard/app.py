
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# PAGE CONFIGURATION

st.set_page_config(
    page_title="SHOTWISE",
    page_icon="🏀",
    layout="wide"
)


# LOAD ANALYTICAL ARTIFACTS

ARTIFACTS = Path(__file__).resolve().parents[1] / "artifacts"


@st.cache_data
def load_data(filename):
    return pd.read_csv(ARTIFACTS / filename)


baseline = load_data("baseline_shot_allocation.csv")
coefficients = load_data("expected_scoring_coefficients.csv")
predictions = load_data("gsw_shot_predictions.csv")
scenarios = load_data("scenario_summary.csv")
oos = load_data("oos_zone_summary.csv")
allocations = load_data("optimized_shot_allocation.csv")


# VISUAL IDENTITY

BLUE = "#1D428A"
GOLD = "#FFC72C"

ZONE_ORDER = [
    "Restricted Area",
    "In The Paint (Non-RA)",
    "Mid-Range",
    "Above the Break 3",
    "Left Corner 3",
    "Right Corner 3",
    "Backcourt"
]


# DASHBOARD HEADER

st.title("🏀 SHOTWISE")

st.subheader(
    "Golden State Warriors | Offensive Decision Support"
)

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


# EXECUTIVE KPIs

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
    f"{moderate['Relative_Improvement_Pct']:+.2f}%"
)

k4.metric(
    "Evaluation Shots",
    f"{len(predictions):,}"
)

st.caption(
    "Scoring metrics represent expected field goal "
    "points per 100 attempts."
)


# ANALYTICS NAVIGATION

tab1, tab2, tab3 = st.tabs([
    "Descriptive Analytics",
    "Predictive Analytics",
    "Prescriptive Analytics"
])


# ==================================================
# DESCRIPTIVE ANALYTICS
# ==================================================

with tab1:

    st.header("Historical Shot Performance")

    st.caption(
        "Development seasons: 2022/2023–2023/2024"
    )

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
            color_discrete_sequence=[BLUE],
            category_orders={
                "SHOT_ZONE_BASIC": ZONE_ORDER
            }
        )

        fig.update_layout(height=450)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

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
            color_discrete_sequence=[GOLD],
            category_orders={
                "SHOT_ZONE_BASIC": ZONE_ORDER
            }
        )

        fig.update_layout(height=450)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown(
        "**Business implication:** Shot volume and scoring "
        "productivity should be evaluated together to identify "
        "potential allocation improvements."
    )


# ==================================================
# PREDICTIVE ANALYTICS
# ==================================================

with tab2:

    st.header("Shot Success Prediction")

    st.caption(
        "Independent evaluation season: 2024/2025"
    )

    players = ["All Players"] + sorted(
        predictions["PLAYER_NAME"]
        .dropna()
        .unique()
        .tolist()
    )

    zones = ["All Zones"] + sorted(
        predictions["SHOT_ZONE_BASIC"]
        .dropna()
        .unique()
        .tolist()
    )

    f1, f2 = st.columns(2)

    with f1:

        player = st.selectbox(
            "Select Player",
            players
        )

    with f2:

        zone = st.selectbox(
            "Select Shot Zone",
            zones
        )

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

        st.warning(
            "No shots available for this selection."
        )

    else:

        p1, p2, p3 = st.columns(3)

        p1.metric(
            "Shot Attempts",
            f"{len(filtered):,}"
        )

        p2.metric(
            "Actual FG%",
            f"{filtered['SHOT_MADE_FLAG'].mean():.2%}"
        )

        p3.metric(
            "Mean Predicted Probability",
            f"{filtered['PREDICTED_PROBABILITY'].mean():.2%}"
        )


        # IMPROVED SHOT LOCATION VISUALIZATION

        chart_data = filtered[
            filtered["LOC_X"].between(-260, 260)
            & filtered["LOC_Y"].between(-60, 750)
        ].copy()

        if not chart_data.empty:

            fig = px.scatter(
                chart_data,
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
                title=(
                    "Shot Location and Predicted "
                    "Success Probability"
                ),
                labels={
                    "LOC_X": "Court X Coordinate",
                    "LOC_Y": "Court Y Coordinate",
                    "PREDICTED_PROBABILITY": "Probability"
                }
            )

            fig.update_traces(
                marker={
                    "size": 5,
                    "opacity": 0.65
                }
            )

            fig.update_layout(
                height=700,
                margin=dict(
                    l=30,
                    r=30,
                    t=60,
                    b=30
                )
            )

            fig.update_xaxes(
                range=[-260, 260],
                constrain="domain",
                zeroline=False
            )

            fig.update_yaxes(
                range=[-60, 750],
                scaleanchor="x",
                scaleratio=1,
                constrain="domain",
                zeroline=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info(
                "No shot locations within the displayed "
                "court coordinate range."
            )

        excluded = len(filtered) - len(chart_data)

        if excluded > 0:

            st.caption(
                f"{excluded:,} shots outside the displayed "
                "coordinate range are omitted from the "
                "location chart only. All selected shots "
                "remain included in the analytical metrics."
            )


        # ACTUAL VS MODEL-BASED SCORING

        comparison = filtered.groupby(
            "SHOT_ZONE_BASIC",
            as_index=False
        ).agg(
            Actual_Points=("ACTUAL_POINTS", "sum"),
            Expected_Points=("EXPECTED_POINTS", "sum"),
            Attempts=("SHOT_MADE_FLAG", "size")
        )

        comparison["Actual PPS"] = (
            comparison["Actual_Points"]
            / comparison["Attempts"]
        )

        comparison["Expected PPS"] = (
            comparison["Expected_Points"]
            / comparison["Attempts"]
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
            color_discrete_sequence=[BLUE, GOLD],
            category_orders={
                "SHOT_ZONE_BASIC": ZONE_ORDER
            }
        )

        fig.update_layout(height=450)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown(
        "**Business implication:** Predicted shot probabilities "
        "provide a quantitative estimate of scoring opportunities."
    )


# ==================================================
# PRESCRIPTIVE ANALYTICS
# ==================================================

with tab3:

    st.header(
        "Offensive Shot Allocation Optimization"
    )

    st.caption(
        "Scenario-based optimization using "
        "development-period scoring estimates."
    )


    # OPTIMIZATION SCENARIO COMPARISON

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
        },
        category_orders={
            "Scenario": [
                "Historical Baseline",
                "Conservative",
                "Moderate",
                "Aggressive"
            ]
        }
    )

    fig.update_layout(
        showlegend=False,
        height=420
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # INTERACTIVE SCENARIO SELECTION

    selected = st.selectbox(
        "Explore Optimization Scenario",
        scenarios["Scenario"].tolist(),
        index=scenarios["Scenario"]
        .tolist()
        .index("Moderate")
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


    # INTERACTIVE SHOT ALLOCATION COMPARISON

    st.subheader(
        "Recommended Shot Allocation"
    )

    st.caption(
        f"Historical baseline compared with "
        f"the selected {selected} scenario."
    )

    allocation_comparison = allocations[
        ["SHOT_ZONE_BASIC", "Historical Baseline"]
    ].copy()

    allocation_comparison["Selected Strategy"] = (
        allocations[selected]
    )

    allocation_comparison["Change"] = (
        allocation_comparison["Selected Strategy"]
        - allocation_comparison["Historical Baseline"]
    )

    fig = px.bar(
        allocation_comparison,
        x="SHOT_ZONE_BASIC",
        y=[
            "Historical Baseline",
            "Selected Strategy"
        ],
        barmode="group",
        title="Historical vs Optimized Shot Allocation",
        labels={
            "SHOT_ZONE_BASIC": "Shot Zone",
            "value": "Attempts per 100 FGA",
            "variable": "Strategy"
        },
        color_discrete_sequence=[BLUE, GOLD],
        category_orders={
            "SHOT_ZONE_BASIC": ZONE_ORDER
        }
    )

    fig.update_layout(height=450)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # SHOT ALLOCATION DECISION TABLE

    st.markdown(
        "#### Shot Allocation Decision Table"
    )

    allocation_table = allocation_comparison.rename(
        columns={
            "SHOT_ZONE_BASIC": "Shot Zone",
            "Historical Baseline": "Baseline Attempts",
            "Selected Strategy": "Selected Attempts",
            "Change": "Change in Attempts"
        }
    )

    st.dataframe(
        allocation_table.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Positive changes indicate increased shot allocation; "
        "negative changes indicate reduced allocation. "
        "All allocation values represent attempts per 100 FGA."
    )


    # SCENARIO-SPECIFIC DECISION INSIGHTS

    increased = allocation_comparison[
        allocation_comparison["Change"] > 0.0001
    ].sort_values(
        "Change",
        ascending=False
    )

    decreased = allocation_comparison[
        allocation_comparison["Change"] < -0.0001
    ].sort_values(
        "Change"
    )

    if selected == "Historical Baseline":

        st.info(
            "The historical baseline maintains the original "
            "shot distribution without reallocation."
        )

    else:

        d1, d2 = st.columns(2)

        with d1:

            st.markdown(
                "**Increase Shot Allocation**"
            )

            if increased.empty:

                st.write("No increases.")

            else:

                for _, row in increased.iterrows():

                    st.write(
                        f"{row['SHOT_ZONE_BASIC']}: "
                        f"+{row['Change']:.2f} attempts"
                    )

        with d2:

            st.markdown(
                "**Reduce Shot Allocation**"
            )

            if decreased.empty:

                st.write("No reductions.")

            else:

                for _, row in decreased.iterrows():

                    st.write(
                        f"{row['SHOT_ZONE_BASIC']}: "
                        f"{row['Change']:.2f} attempts"
                    )


    # EXPECTED SCORING PRODUCTIVITY

    st.subheader(
        "Expected Scoring Productivity"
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
        color_discrete_sequence=[BLUE],
        category_orders={
            "SHOT_ZONE_BASIC": ZONE_ORDER
        }
    )

    fig.update_layout(height=420)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # OUT-OF-SAMPLE EVALUATION

    st.subheader(
        "Out-of-Sample Evaluation"
    )

    st.caption(
        "Independent evaluation season: 2024/2025"
    )

    fig = px.bar(
        oos,
        x="SHOT_ZONE_BASIC",
        y=[
            "Development_Expected_PPS",
            "Expected_PPS"
        ],
        barmode="group",
        title="Development vs Evaluation Season",
        labels={
            "SHOT_ZONE_BASIC": "Shot Zone",
            "value": "Expected Points per Shot",
            "variable": "Period"
        },
        color_discrete_sequence=[BLUE, GOLD],
        category_orders={
            "SHOT_ZONE_BASIC": ZONE_ORDER
        }
    )

    fig.update_layout(height=450)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # FINAL BUSINESS RECOMMENDATION

    st.subheader(
        "Strategic Recommendation"
    )

    st.success(
        "Recommended Strategy: Moderate Scenario"
    )

    r1, r2, r3 = st.columns(3)

    r1.metric(
        "Recommended Expected Points",
        f"{moderate['Expected_Points']:.2f}"
    )

    r2.metric(
        "Development Improvement",
        f"{moderate['Relative_Improvement_Pct']:+.2f}%"
    )

    r3.metric(
        "Out-of-Sample Improvement",
        "+1.96%"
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

    st.markdown(
        "**Business implication:** The Moderate Scenario "
        "provides a model-based alternative to the historical "
        "shot distribution while limiting the magnitude "
        "of shot reallocation."
    )

    st.caption(
        "These results are model-based estimates, not "
        "guaranteed or causally established improvements "
        "in actual basketball performance."
    )


# DASHBOARD FOOTER

st.divider()

st.caption(
    "SHOTWISE | Enterprise Analytics Final Project"
)
