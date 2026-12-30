import json
from pathlib import Path
from datetime import datetime, timezone

LOG_FILE = Path(__file__).parent / "logs" / "transactions.jsonl"


def log_transaction(transaction):

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    transaction["timestamp"] = datetime.now(timezone.utc).isoformat()

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(transaction) + "\n")


# Record individual execution steps associated with an AI request.
def log_step(transaction_id, step):

    # Save the execution step with its original transaction ID.
    log_transaction({
        "transaction_id": transaction_id,
        "event": "trace",
        "step": step
    })

# Estimate API cost in USD using GPT-4.1 mini standard pricing.
def calculate_cost(input_tokens, output_tokens):

    # Define the prices per million tokens.
    input_price = 0.40
    output_price = 1.60

    # Calculate the estimated input cost.
    input_cost = input_tokens * input_price / 1_000_000

    # Calculate the output cost.
    output_cost = output_tokens * output_price / 1_000_000

    # Return the estimated total cost in dollars.
    return input_cost + output_cost