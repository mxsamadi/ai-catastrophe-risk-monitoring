# AI-Powered CAT Risk Monitoring

## Live Demo

## Live Demo

[Launch AI-Powered CAT Risk Monitoring Dashboard](https://ai-catastrophe-risk-monitoring.streamlit.app/)

## Project Overview

An AI-powered catastrophe (CAT) risk monitoring and decision-support system designed for property and casualty (P&C) insurance portfolios.

The system integrates statistical analysis, predictive modeling, mathematical optimization, Generative AI, and Agentic AI to help risk managers identify, investigate, and manage deteriorating catastrophe risk.

## Business Objectives

- Monitor catastrophe risk across geographic regions.
- Detect unusual increases in CAT load.
- Quantify risk and pricing contributions to CAT load deterioration.
- Forecast future catastrophe risk trends.
- Evaluate premium adjustment and risk mitigation scenarios.
- Generate AI-powered risk assessments and management insights.
- Monitor application reliability, latency, token consumption, and estimated API costs.
- Systematically evaluate forecasting performance and AI-generated response quality.

## Dataset

The project uses synthetic monthly insurance portfolio data covering five U.S. states (CA, FL, MD, NY, and TX) from January 2023 through December 2025.

The dataset contains 180 observations.

## Key Risk Metrics

| Metric | Definition |
|---|---|
| TIV | Total Insured Value |
| WP | Written Premium |
| CAT AAL | Catastrophe Average Annual Loss |
| XCAT AAL | Non-catastrophe Average Annual Loss |
| Average Rate | WP / TIV |
| CAT Loss Cost Rate | CAT AAL / TIV |
| CAT Load | CAT AAL / WP |

## Methodology

### 1. Exploratory Data Analysis

Analyze historical catastrophe risk trends, geographic concentration, premium adequacy, and portfolio-level risk metrics.

### 2. Statistical Anomaly Detection

Identify deteriorating risk using rolling Z-scores and year-over-year CAT load changes.

### 3. Risk and Pricing Attribution Analysis

Decompose changes in CAT load into two components:

- Risk effect: contribution from changes in catastrophe loss cost rates.
- Pricing effect: contribution from changes in average premium rates.

This mathematical decomposition quantifies the contribution
of each component without establishing causation.

### 4. Time-Series Forecasting

Apply linear regression to historical CAT load trends to generate twelve-month forecasts for each state.

### 5. Mathematical Optimization

Apply linear programming to minimize weighted intervention costs while achieving a target CAT load under hypothetical premium adjustment and CAT AAL reduction constraints.

### 6. Generative AI and Agentic AI

- Generate business-friendly risk assessments.
- Dynamically select analytical tools based on user questions in the notebook.
- Investigate risk alerts and underlying drivers.
- Evaluate alternative optimization scenarios.

### 7. Interactive Dashboard

A Streamlit dashboard provides:

- State-level risk monitoring.
- Key insurance risk metrics.
- Historical and forecasted CAT load.
- Risk alerts and driver analysis.
- Optimization results.
- Generative AI risk assistant.

### 8. Application Observability

The application incorporates lightweight observability mechanisms
to monitor operational performance and support troubleshooting.

Implemented capabilities include:

- Transaction logging using structured JSONL records.
- Unique transaction identifiers for each AI request.
- Execution tracing across context preparation, prompt construction, and LLM API calls.
- End-to-end server-side latency and LLM API latency measurement.
- Input, output, and total token usage tracking.
- Estimated API cost calculation.
- Successful and failed transaction monitoring.

### 9. Forecast Performance Evaluation

Forecasting performance is evaluated using chronological backtesting
to prevent future observations from influencing model training.

The evaluation includes:

- Training period: January 2023 through December 2024.
- Testing period: January 2025 through December 2025.
- Mean Absolute Error (MAE).
- Root Mean Squared Error (RMSE).
- Comparison against a naive forecasting baseline.
- State-level percentage improvement relative to the baseline.

Linear regression outperformed the naive baseline across all
five states on the synthetic dataset.

### 10. Generative AI Evaluation

The AI assistant is evaluated using predefined test questions,
reference answers, and supporting analytical evidence.

The evaluation framework includes:

- Automated numerical matching supporting both percentages and decimal ratios.
- LLM-as-a-Judge evaluation.
- Answer accuracy assessment.
- Factual groundedness assessment.
- Detection of incorrect or unsupported factual claims.
- Negative control testing using deliberately unsupported causal conclusions.
- JSON-mode output to improve evaluation response reliability.
- Shared prompt construction between the application and evaluation script.

Automated evaluation results are preliminary and require human
review and further testing.

### 11. Application Performance Monitoring Dashboard

The Streamlit application includes monitoring sections displaying:

- Total completed requests.
- Transaction success rate.
- Average response latency.
- Recorded estimated API cost.
- State-level forecasting performance.
- Forecast improvement relative to the naive baseline.
- Judge-assessed AI accuracy, groundedness, and hallucination rate.

Additional latency and token usage statistics are calculated
in the analytical notebook.

## Key Findings

Based on the synthetic dataset:

- Florida exhibits the most significant CAT load deterioration.
- The mathematical decomposition attributes most of Florida's CAT load deterioration to increasing catastrophe loss cost rates.
- Florida's CAT load is projected to reach approximately 59% by December 2026 under a linear trend continuation assumption.
- An illustrative optimization scenario demonstrates how premium adjustments and CAT AAL reductions could achieve a target CAT load of 45%.

## Evaluation Results

### Forecast Performance

| State | MAE (pp) | RMSE (pp) | Baseline MAE (pp) | Improvement |
|---|---:|---:|---:|---:|
| CA | 0.632 | 0.759 | 1.833 | 65.52% |
| FL | 0.732 | 0.916 | 5.367 | 86.36% |
| MD | 0.204 | 0.251 | 0.221 | 7.66% |
| NY | 0.266 | 0.330 | 0.344 | 22.61% |
| TX | 0.726 | 0.980 | 1.880 | 61.36% |

### AI Response Evaluation

| Metric | Preliminary Result |
|---|---:|
| Numerical Match Rate | 100% (3 questions) |
| Judge-Assessed Accuracy | 100% (4 questions) |
| Judge-Assessed Groundedness | 100% (4 questions) |
| Judge-Assessed Hallucination Rate | 0% (4 questions) |
| Negative Control Test | Passed |

The negative control test confirmed that the evaluator could
identify a deliberately unsupported causal claim.

These results are based on a small synthetic evaluation dataset
and should not be interpreted as production performance guarantees.
Manual inspection revealed terminology errors that the LLM judge
did not consistently detect.

### Application Performance

A local monitoring snapshot recorded:

| Metric | Result |
|---|---:|
| Completed Requests | 6 |
| Success Rate | 100% |
| Average Latency | 11.46 seconds |
| Recorded Estimated API Cost | $0.0122 |

These metrics are illustrative and change as new transactions
are recorded. Latency and cost calculations include only
transactions containing the corresponding measurements.

## Technology Stack

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Jupyter Notebook
- OpenAI API
- Streamlit
- Git and GitHub

## Running the Application

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file containing your OpenAI API key:

```text
OPENAI_API_KEY=your_api_key
```

Launch the dashboard:

```bash
streamlit run app.py
```

## Limitations

This project is a proof of concept using synthetic insurance data. Forecasts assume historical trends continue, and optimization constraints are illustrative rather than actual underwriting recommendations.

The dashboard uses exported analytical results. Updated data requires rerunning the analytical notebook.

The system supports risk management decisions but does not replace commercial catastrophe models, actuarial judgment, or underwriting expertise.

Risk and pricing attribution is mathematical rather than causal. Identifying underlying causes requires more granular data and further investigation.

### Monitoring and Evaluation Limitations

- Transaction logs are stored locally rather than in a centralized persistent monitoring system.
- Streamlit Cloud application restarts may reset local logs.
- Numerical matching verifies the presence of expected values but does not fully evaluate their context.
- LLM judges may produce incorrect assessments and require calibration against human-reviewed examples.
- The AI evaluation dataset is small and synthetic.
- API cost estimates depend on configured model pricing and do not account for caching discounts.
- Production deployment would require additional security, scalability, reliability, and monitoring controls.

## Author

Max Samadi, Ph.D.

Data Science | Machine Learning | Risk Analytics | Mathematical Optimization | Generative AI