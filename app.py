# Import logging, tracing, and cost calculation functions.
from observability import log_transaction, log_step, calculate_cost
from uuid import uuid4   # uuid4() generates a unique identifier for each transaction

# Import time functions for measuring execution duration.
import time

# Import the shared AI prompt construction function.
from risk_assistant import build_prompt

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

st.caption(
    "Risk and pricing effects quantify mathematical contributions "
    "to CAT load changes and do not establish causation."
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

        # Generate one unique ID for the entire AI request.
        transaction_id = str(uuid4())

        # Record the starting time of the entire AI request.
        start_time = time.perf_counter()

        # Record the beginning of the user request.
        log_step(transaction_id, "request_started")

        context = {
            "state": state,
            "latest_metrics": latest.to_dict(),
            "historical_data": state_df.to_dict("records"),
            "forecast": state_forecast.to_dict("records"),
            "optimization": opt.to_dict()
        }

        # Record successful preparation of analytical data.
        log_step(transaction_id, "context_prepared")

        # Construct the AI prompt using analytical results and the user question.
        prompt = build_prompt(context, question)

        # Record successful preparation of the LLM prompt.
        log_step(transaction_id, "prompt_prepared")

        with st.spinner("Analyzing CAT risk..."):

            try:
                
                client = OpenAI() 

                # Record the start of the OpenAI API call.
                log_step(transaction_id, "llm_started")
                
                # Start measuring API execution time.
                llm_start = time.perf_counter()  
                
                response = client.responses.create(
                    model=os.getenv(
                        "OPENAI_MODEL", "gpt-4.1-mini"
                    ),
                    input=prompt
                )

                # Calculate the total duration of the LLM API call in seconds.
                llm_latency = time.perf_counter() - llm_start

                # Record the completion of the OpenAI API call.
                log_step(transaction_id, "llm_completed")

                st.markdown(response.output_text)

                # Calculate the total server-side processing time in seconds.
                total_latency = time.perf_counter() - start_time

                # Record a successful AI transaction for monitoring and performance evaluation.
                log_transaction({
                    # Associate this log with the original user request.
                    "transaction_id": transaction_id,
                    "state": state,
                    "status": "success",
                    "model": os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
                    # Record LLM API latency in seconds.
                    "llm_latency": round(llm_latency, 3),
                    # Record total server-side request latency in seconds.
                    "total_latency": round(total_latency, 3),
                    # Record the number of tokens sent to the LLM.
                    "input_tokens": response.usage.input_tokens,
                    # Record the number of tokens generated by the LLM.
                    "output_tokens": response.usage.output_tokens,
                    # Record total token consumption for the request.
                    "total_tokens": response.usage.total_tokens,
                    # Estimate API cost for GPT-4.1 mini in USD.
                    "estimated_cost": round(calculate_cost(
                        response.usage.input_tokens,
                        response.usage.output_tokens
                    ), 6) if os.getenv("OPENAI_MODEL", "gpt-4.1-mini") == "gpt-4.1-mini" else None,
                })

                
            except Exception as e:

                # Save information about the failed AI request.
                log_transaction({
                    # Associate this log with the original user request.
                    "transaction_id": transaction_id,
                    "state": state,
                    "status": "failed",
                    "error_type": type(e).__name__
                })

                # Display the error message in the dashboard.
                st.error(f"Analysis failed: {e}")

# Separate the monitoring dashboard from the risk assistant.
st.divider()

# Create a collapsible application monitoring section.
with st.expander("Application Performance Monitoring"):

    # Locate the application transaction log.
    log_file = Path(__file__).parent / "logs" / "transactions.jsonl"

    # Check whether transaction logs are available.
    if log_file.exists():

        # Load transaction logs and execution traces.
        logs = pd.read_json(log_file, lines=True)

        # Select final transaction records and exclude trace events.
        transactions = logs[
            logs["status"].isin(["success", "failed"])
        ].drop_duplicates("transaction_id", keep="last")

        # Check whether completed transactions are available.
        if not transactions.empty:

            # Calculate the total number of completed requests.
            total_requests = len(transactions)

            # Calculate the percentage of successful requests.
            success_rate = (
                transactions["status"] == "success"
            ).mean() * 100

            # Select successful transactions for latency evaluation.
            successful = transactions[
                transactions["status"] == "success"
            ]

            # Calculate average response time and recorded API cost.
            avg_latency = successful.get(
                "total_latency", pd.Series(dtype=float)
            ).mean()

            total_cost = successful.get(
                "estimated_cost", pd.Series(dtype=float)
            ).sum(min_count=1)

            # Create four dashboard metrics.
            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Requests", total_requests)

            col2.metric("Success Rate", f"{success_rate:.1f}%")

            col3.metric(
                "Average Latency",
                f"{avg_latency:.2f} sec"
                if pd.notna(avg_latency) else "N/A"
            )

            col4.metric(
                "Recorded Estimated Cost",
                f"${total_cost:.4f}"
                if pd.notna(total_cost) else "N/A"
            )

        else:
            st.info("No completed transactions available.")

    else:
        st.info("No application logs available yet.")


# Create a collapsible section for model and AI evaluation results.
with st.expander("Model and AI Evaluation"):

    st.subheader("Forecast Performance")

    # Locate the exported forecast evaluation results.
    forecast_eval_path = data_dir / "cat_forecast_evaluation.csv"

    # Check whether forecast evaluation results are available.
    if forecast_eval_path.exists():

        # Load forecasting accuracy and baseline comparison results.
        forecast_eval = pd.read_csv(forecast_eval_path)

        # Display forecasting performance across all states.
        st.dataframe(forecast_eval.round(3))

        # Compare linear regression against the naive baseline.
        st.bar_chart(
            forecast_eval.set_index("state")[
                ["MAE_pp", "Baseline_MAE_pp"]
            ]
        )

        st.caption(
            "Forecast accuracy is evaluated on the 2025 holdout "
            "period using synthetic insurance data."
        )

    else:
        st.info("Forecast evaluation results are unavailable.")

    st.subheader("AI Response Evaluation")

    # Locate the exported LLM judge evaluation results.
    ai_eval_path = data_dir / "ai_judge_results.csv"

    # Check whether AI evaluation results are available.
    if ai_eval_path.exists():

        # Load AI evaluation scores.
        ai_eval = pd.read_csv(ai_eval_path)

        # Calculate the judge-assessed accuracy rate.
        accuracy = ai_eval["accuracy"].mean() * 100

        # Calculate the judge-assessed groundedness rate.
        groundedness = ai_eval["groundedness"].mean() * 100

        # Calculate the judge-assessed hallucination rate.
        hallucination = ai_eval["hallucination"].mean() * 100

        # Create three evaluation metrics.
        col1, col2, col3 = st.columns(3)

        col1.metric("Accuracy", f"{accuracy:.1f}%")

        col2.metric("Groundedness", f"{groundedness:.1f}%")

        col3.metric("Hallucination Rate", f"{hallucination:.1f}%")

        # Explain the limitations of the evaluation.
        st.caption(
            f"LLM-as-a-Judge evaluation based on {len(ai_eval)} "
            "synthetic test questions. Results are preliminary "
            "and require human validation."
        )

    else:
        st.info("AI evaluation results are unavailable.")