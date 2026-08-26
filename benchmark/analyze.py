import json
import statistics
from pathlib import Path
import pandas as pd

INPUT = Path("results/benchmark_results.json")
OUT = Path("results/benchmark_summary.csv")

def main():
    raw = json.loads(INPUT.read_text(encoding="utf-8"))
    rows = []
    for model in raw["configuration"]["models"]:
        subset = [x for x in raw["results"] if x["model"] == model]
        if not subset:
            continue
        rows.append({
            "model": model,
            "median_total_s": statistics.median(x["total_duration_s"] for x in subset),
            "median_load_s": statistics.median(x["load_duration_s"] for x in subset),
            "median_prompt_tok_s": statistics.median(x["prompt_tokens_per_s"] for x in subset if x["prompt_tokens_per_s"] > 0),
            "median_generation_tok_s": statistics.median(x["generation_tokens_per_s"] for x in subset if x["generation_tokens_per_s"] > 0),
            "median_generated_tokens": statistics.median(x["generated_tokens"] for x in subset),
            "runs": len(subset),
            "quality_score_1_to_5": ""
        })
    df = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(df.to_string(index=False))
    print(f"\nSaved: {OUT}")

if __name__ == "__main__":
    main()
