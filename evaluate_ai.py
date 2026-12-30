# Import libraries for loading analytical results.
import pandas as pd
from pathlib import Path

# Locate the data directory.
data_dir = Path(__file__).parent / "data"

# Load historical analytical results.
df = pd.read_csv(
    data_dir / "cat_processed.csv",
    parse_dates=["month"]
)

# Load optimization results.
optimization_df = pd.read_csv(
    data_dir / "cat_optimization.csv"
)

# Retrieve the latest California observation.
ca = df[df["state"] == "CA"].sort_values("month").iloc[-1]

# Retrieve the latest Florida observation.
fl = df[df["state"] == "FL"].sort_values("month").iloc[-1]

# Retrieve the Florida optimization scenario.
fl_opt = optimization_df[
    optimization_df["state"] == "FL"
].iloc[0]

# Define evaluation questions and expected answers.
test_cases = [
    {
        "state": "CA",
        "question": "What is the latest CAT load?",
        "expected_answer": f"{ca['cat_load']:.2%}"
    },
    {
        "state": "FL",
        "question": "What is the latest CAT load?",
        "expected_answer": f"{fl['cat_load']:.2%}"
    },
    {
        "state": "FL",
        "question": "What is the optimized CAT load?",
        "expected_answer": f"{fl_opt['optimized_cat_load']:.2%}"
    },
    {
        "state": "FL",
        "question": "Did climate change cause the CAT load deterioration?",
        "expected_answer": "Causation cannot be established from the available data."
    }
]

import os
import time
from dotenv import load_dotenv
from openai import OpenAI
from risk_assistant import build_prompt

# Load environment variables containing the API key.
load_dotenv()

# Initialize the OpenAI client.
client = OpenAI()

# Load forecast results used by the Streamlit application.
forecast_df = pd.read_csv(
    data_dir / "cat_forecasts.csv",
    parse_dates=["month"]
)

# Create a list to store evaluation results.
evaluation_results = []

# Evaluate each question in the test dataset.
for test in test_cases:

    # Retrieve the state and question being evaluated.
    state = test["state"]
    question = test["question"]

    # Retrieve historical data for the selected state.
    state_df = df[df["state"] == state].sort_values("month")

    # Retrieve forecasts for the selected state.
    state_forecast = forecast_df[
        forecast_df["state"] == state
    ].sort_values("month")

    # Retrieve the optimization scenario for the selected state.
    opt = optimization_df[
        optimization_df["state"] == state
    ].iloc[0]

    # Prepare the same analytical context used by the dashboard.
    context = {
        "state": state,
        "latest_metrics": state_df.iloc[-1].to_dict(),
        "historical_data": state_df.to_dict("records"),
        "forecast": state_forecast.to_dict("records"),
        "optimization": opt.to_dict()
    }

    # Construct the prompt using the shared function.
    prompt = build_prompt(context, question)

    # Start measuring LLM response time.
    start = time.perf_counter()

    # Send the evaluation question to the LLM.
    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        input=prompt
    )

    # Calculate LLM API latency in seconds.
    latency = time.perf_counter() - start

    # Store the expected and generated answers for evaluation.
    evaluation_results.append({
        "state": state,
        "question": question,
        "expected_answer": test["expected_answer"],
        "actual_answer": response.output_text,
        "latency": round(latency, 3),
        "total_tokens": response.usage.total_tokens
    })

    # Display evaluation progress.
    print(f"Completed: {state} - {question}")

# Convert collected evaluation results into a DataFrame.
results_df = pd.DataFrame(evaluation_results)

# Save the results for systematic accuracy evaluation.
results_df.to_csv(
    data_dir / "ai_evaluation_results.csv",
    index=False
)

# Display the evaluation dataset.
print(pd.DataFrame(test_cases).to_string(index=False))

# Display each evaluation question and its corresponding answers.
for _, row in results_df.iterrows():

    print("-" * 80)

    # Display the state and evaluation question.
    print("State:", row["state"])
    print("Question:", row["question"])

    # Display the reference answer.
    print("Expected:", row["expected_answer"])

    # Display the actual LLM-generated answer.
    print("Actual:", row["actual_answer"])