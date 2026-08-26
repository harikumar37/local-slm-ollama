import argparse
import json
import platform
import statistics
import time
from pathlib import Path
import requests
import psutil

DEFAULT_URL = "http://localhost:11434"

def ns_to_s(x):
    return x / 1e9 if x else 0.0

def run_one(base_url, model, prompt, temperature=0.2, max_tokens=256):
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens
        }
    }
    wall_start = time.perf_counter()
    r = requests.post(
        f"{base_url.rstrip('/')}/api/chat",
        json=payload,
        timeout=900
    )
    wall_end = time.perf_counter()
    r.raise_for_status()
    data = r.json()

    eval_s = ns_to_s(data.get("eval_duration", 0))
    prompt_s = ns_to_s(data.get("prompt_eval_duration", 0))
    eval_count = data.get("eval_count", 0) or 0
    prompt_count = data.get("prompt_eval_count", 0) or 0

    return {
        "wall_time_s": round(wall_end - wall_start, 4),
        "total_duration_s": round(ns_to_s(data.get("total_duration", 0)), 4),
        "load_duration_s": round(ns_to_s(data.get("load_duration", 0)), 4),
        "prompt_eval_s": round(prompt_s, 4),
        "prompt_tokens": prompt_count,
        "generated_tokens": eval_count,
        "generation_s": round(eval_s, 4),
        "prompt_tokens_per_s": round(prompt_count / prompt_s, 3) if prompt_s else 0,
        "generation_tokens_per_s": round(eval_count / eval_s, 3) if eval_s else 0,
        "response": data.get("message", {}).get("content", "")
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+",
                    default=["llama3.2:3b", "qwen3:4b", "gemma3:4b"])
    ap.add_argument("--base-url", default=DEFAULT_URL)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--max-tokens", type=int, default=256)
    ap.add_argument("--temperature", type=float, default=0.2)
    ap.add_argument("--warmup", action="store_true")
    ap.add_argument("--prompts", default="benchmark/prompts.json")
    ap.add_argument("--out", default="results/benchmark_results.json")
    args = ap.parse_args()

    prompts = json.loads(Path(args.prompts).read_text(encoding="utf-8"))
    hardware = {
        "os": platform.platform(),
        "cpu": platform.processor() or platform.machine(),
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cpus": psutil.cpu_count(logical=True),
        "ram_gb": round(psutil.virtual_memory().total / 1024**3, 2),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    all_results = []
    for model in args.models:
        if args.warmup:
            run_one(args.base_url, model, "Reply with exactly: READY",
                    args.temperature, 16)

        for p in prompts:
            runs = []
            for run_id in range(1, args.runs + 1):
                result = run_one(
                    args.base_url, model, p["prompt"],
                    args.temperature, args.max_tokens
                )
                result.update({
                    "model": model,
                    "prompt_id": p["id"],
                    "category": p["category"],
                    "run": run_id
                })
                runs.append(result)
                all_results.append(result)

            # Median is more robust than a single run for noisy laptop measurements.
            med = statistics.median
            print(
                f"{model:16} {p['id']} | "
                f"median total={med(x['total_duration_s'] for x in runs):7.2f}s | "
                f"median tok/s={med(x['generation_tokens_per_s'] for x in runs):6.2f}"
            )

    output = {
        "hardware": hardware,
        "configuration": {
            "runs_per_prompt": args.runs,
            "temperature": args.temperature,
            "max_tokens": args.max_tokens,
            "models": args.models
        },
        "results": all_results
    }

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(output, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved: {args.out}")

if __name__ == "__main__":
    main()
