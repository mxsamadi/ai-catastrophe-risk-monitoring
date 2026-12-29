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

## Key Findings

Based on the synthetic dataset:

- Florida exhibits the most significant CAT load deterioration.
- The mathematical decomposition attributes most of Florida's CAT load deterioration to increasing catastrophe loss cost rates.
- Florida's CAT load is projected to reach approximately 59% by December 2026 under a linear trend continuation assumption.
- An illustrative optimization scenario demonstrates how premium adjustments and CAT AAL reductions could achieve a target CAT load of 45%.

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

## Author

Max Samadi, Ph.D.

Data Science | Machine Learning | Risk Analytics | Mathematical Optimization | Generative AI