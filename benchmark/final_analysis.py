import pandas as pd
from pathlib import Path


BENCHMARK_FILE = Path("results/benchmark_summary.csv")
QUALITY_FILE = Path("results/quality_evaluation_scored.csv")

benchmark = pd.read_csv(BENCHMARK_FILE)
quality = pd.read_csv(QUALITY_FILE)


# Convert quality columns to numeric
quality_columns = [
    "correctness",
    "instruction_following",
    "completeness",
    "clarity",
    "quality_score",
]

for column in quality_columns:
    quality[column] = pd.to_numeric(
        quality[column],
        errors="coerce"
    )


# Model-level quality summary
quality_summary = (
    quality
    .groupby("model")[quality_columns]
    .mean()
    .reset_index()
)


# Merge performance + quality
comparison = benchmark.merge(
    quality_summary,
    on="model",
    how="left"
)


# Speed ranking
comparison["speed_rank"] = (
    comparison["median_generation_tok_s"]
    .rank(
        ascending=False,
        method="min"
    )
    .astype(int)
)


# Quality ranking
comparison["quality_rank"] = (
    comparison["quality_score"]
    .rank(
        ascending=False,
        method="min"
    )
    .astype(int)
)


# Overall display
columns = [
    "model",
    "median_total_s",
    "median_load_s",
    "median_generation_tok_s",
    "median_generated_tokens",
    "correctness",
    "instruction_following",
    "completeness",
    "clarity",
    "quality_score",
    "speed_rank",
    "quality_rank",
]


print("\nFINAL MODEL COMPARISON")
print("=" * 100)

print(
    comparison[columns].to_string(
        index=False
    )
)


# Save final comparison
output = Path(
    "results/final_model_comparison.csv"
)

comparison[columns].to_csv(
    output,
    index=False
)

print("\nSaved:", output)