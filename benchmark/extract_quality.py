import json
import csv
from pathlib import Path


INPUT_FILE = Path("results/benchmark_results.json")
OUTPUT_FILE = Path("results/quality_evaluation.csv")


# Load benchmark results
data = json.loads(
    INPUT_FILE.read_text(encoding="utf-8")
)


# Keep the first run for each model + prompt.
# The performance benchmark still uses all 3 runs.
seen = set()
rows = []


for result in data["results"]:

    key = (
        result["model"],
        result["prompt_id"]
    )

    if key in seen:
        continue

    seen.add(key)

    rows.append({
        "model": result["model"],
        "prompt_id": result["prompt_id"],
        "category": result["category"],
        "response": result["response"],

        "correctness": "",
        "instruction_following": "",
        "completeness": "",
        "clarity": "",

        "quality_score": ""
    })


# Save quality dataset
with OUTPUT_FILE.open(
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "model",
            "prompt_id",
            "category",
            "response",
            "correctness",
            "instruction_following",
            "completeness",
            "clarity",
            "quality_score"
        ]
    )

    writer.writeheader()
    writer.writerows(rows)


print(f"Selected {len(rows)} responses")
print(f"Saved: {OUTPUT_FILE}")