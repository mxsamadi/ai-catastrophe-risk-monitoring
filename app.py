import os
import json

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="CAT Risk Monitoring",
    layout="wide"
)

st.title("AI-Powered CAT Risk Monitoring")

st.markdown(
    "Catastrophe risk analytics, forecasting, "
    "optimization, and AI-powered decision support."
)

# Load analytical results
data_dir = Path(__file__).parent / "data"

df = pd.read_csv(
    data_dir / "cat_processed.csv",
    parse_dates=["month"]
)

forecast_df = pd.read_csv(
    data_dir / "cat_forecasts.csv",
    parse_dates=["month"]
)

optimization_df = pd.read_csv(
    data_dir / "cat_optimization.csv"
)

# State selection
state = st.sidebar.selectbox(
    "Select State",
    sorted(df["state"].unique())
)

state_df = df[df["state"] == state].sort_values("month")

latest = state_df.iloc[-1]

# Key risk metrics
st.subheader(f"Risk Overview — {state}")

col1, col2, col3, col4 = st.columns(4)

col1.metric("TIV", f"${latest['TIV']:,.0f}")

col2.metric("Written Premium", f"${latest['WP']:,.0f}")

col3.metric("CAT AAL", f"${latest['CAT_AAL']:,.0f}")

col4.metric(
    "CAT Load",
    f"{latest['cat_load']:.2%}"
)


st.subheader("Historical and Forecasted CAT Load")

state_forecast = forecast_df[
    forecast_df["state"] == state
].sort_values("month")

historical = state_df.set_index("month")["cat_load"] * 100

forecast = (
    state_forecast.set_index("month")["forecast_cat_load"] * 100
)

chart_data = pd.concat(
    [
        historical.rename("Historical CAT Load (%)"),
        forecast.rename("Forecast CAT Load (%)")
    ],
    axis=1
)

st.line_chart(chart_data)

st.subheader("Risk Monitoring and Attribution Analysis")

if latest["alert"]:
    st.warning("Active CAT risk alert")
else:
    st.success("No active CAT risk alert")

col1, col2, col3 = st.columns(3)

col1.metric(
    "YoY CAT Load Change",
    f"{latest['change_pp']:.2f} pp"
)

col2.metric(
    "Risk Effect",
    f"{latest['risk_effect_pp']:.2f} pp"
)

col3.metric(
    "Pricing Effect",
    f"{latest['pricing_effect_pp']:.2f} pp"
)

st.subheader("Optimization Scenario")

opt = optimization_df[
    optimization_df["state"] == state
].iloc[0]

if opt["status"] == "Optimal":

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Forecast CAT Load",
        f"{opt['forecast_cat_load']:.2%}"
    )

    col2.metric(
        "Premium Increase",
        f"{opt['premium_increase']:.2%}"
    )

    col3.metric(
        "CAT AAL Reduction",
        f"{opt['risk_reduction']:.2%}"
    )

    st.caption(
    "Risk and pricing effects quantify mathematical contributions "
    "to CAT load changes and do not establish causation."
)

    col4.metric(
        "Optimized CAT Load",
        f"{opt['optimized_cat_load']:.2%}"
    )

else:
    st.warning("No feasible optimization solution.")

st.caption(
    "Illustrative optimization scenario based on "
    "synthetic data and hypothetical business constraints."
)

st.divider()

st.subheader("AI-Powered Risk Assistant")

st.caption(
    "Ask questions about CAT risk, forecasts, "
    "risk drivers, and optimization scenarios."
)

question = st.text_area(
    "Ask a risk management question",
    placeholder="Why is CAT load increasing in this state?"
)

if st.button("Analyze Risk"):

    if not question.strip():

        st.warning("Please enter a question.")

    elif not os.getenv("OPENAI_API_KEY"):

        st.error("OpenAI API key is missing.")

    else:

        context = {
            "state": state,
            "latest_metrics": latest.to_dict(),
            "historical_data": state_df.to_dict("records"),
            "forecast": state_forecast.to_dict("records"),
            "optimization": opt.to_dict()
        }

        prompt = f"""
        You are a catastrophe risk management analyst.

        Analyze the following synthetic insurance data:

        {json.dumps(context, default=str)}

        User question:
        {question}

        Instructions:
        - Use only the provided analytical results.
        - Do not invent numerical values.
        - Explain findings in business-friendly language.
        - Distinguish forecasts from historical results.
        - Treat optimization results as hypothetical scenarios.
        - Highlight relevant limitations.
        - Distinguish mathematical attribution from causation.
        - Explain risk and pricing effects as mathematical contributions.
        - Do not infer underlying causes without supporting evidence.
        - Clearly identify potential causes as hypotheses requiring further investigation.
        """

        with st.spinner("Analyzing CAT risk..."):

            try:

                client = OpenAI()

                response = client.responses.create(
                    model=os.getenv(
                        "OPENAI_MODEL", "gpt-4.1-mini"
                    ),
                    input=prompt
                )

                st.markdown(response.output_text)

            except Exception as e:

                st.error(f"Analysis failed: {e}")