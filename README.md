# Local SLM Inference & Benchmarking with Ollama

## Overview

This project implements a local Small Language Model (SLM) inference application using Ollama.

The objective is to run language models locally without sending prompts to external cloud APIs, measure inference performance on the same hardware, compare multiple models, and study the trade-off between response quality and inference speed.

The project evaluates:

- Inference latency
- Model loading time
- Prompt processing speed
- Generation throughput (tokens/second)
- Human-evaluated response quality
- Privacy implications
- Local hardware requirements
- Quality-vs-speed trade-offs

Three models were evaluated using the same hardware and the same standardized prompt set:

- Llama 3.2 3B
- Qwen3 4B
- Gemma3 4B

---

## Project Objectives

The main objectives are:

1. Run language models locally using Ollama.
2. Avoid dependency on cloud inference APIs during model execution.
3. Benchmark multiple models under identical conditions.
4. Measure latency and generation throughput.
5. Evaluate response quality using a standardized prompt workload.
6. Analyze the relationship between model size, speed, and quality.
7. Understand the practical trade-offs of local inference.
8. Design the application so that it can be reused on future GPU-enabled hardware.

---

## System Architecture

```text
                   User
                    |
                    v
             Local SLM App
                    |
                    v
              Ollama Client
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Llama3     Qwen3    Gemma3
        3B          4B        4B
          |         |         |
          +---------+---------+
                    |
                    v
             Local Inference
                    |
          +---------+---------+
          |                   |
          v                   v
     Performance          Quality
     Benchmarking        Evaluation
          |                   |
          v                   v
    CSV / JSON Results   Quality Scores
          |                   |
          +---------+---------+
                    |
                    v
             Final Analysis