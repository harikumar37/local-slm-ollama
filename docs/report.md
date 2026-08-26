# Local SLM App with Ollama: Privacy, Latency and Cost Trade-offs

## 1. Objective

Build an offline-capable local language-model application using Ollama and compare three small language models on identical hardware.

Models:

1. Llama 3.2 3B
2. Qwen3 4B
3. Gemma 3 4B

The experiment measures inference speed and evaluates response quality using the same prompt set.

## 2. Why local SLM inference?

Local inference can keep prompts and outputs on the user's machine, remove network round trips, and avoid per-request hosted API charges. The trade-off is that the user's hardware becomes the inference infrastructure: RAM/VRAM, compute, storage, thermals, and power all matter.

## 3. Experimental controls

Keep these constant across models:

- Same computer
- Same Ollama installation
- Same prompt set
- Same temperature
- Same maximum output token limit
- Same number of repeated runs
- Same warm-up policy
- No other heavy workload during measurement

The benchmark records Ollama's reported timing counters as well as wall-clock time.

## 4. Metrics

### Latency

- Total duration: end-to-end request duration.
- Load duration: model loading overhead.
- Prompt evaluation duration: time spent processing the input.
- Generation duration: time spent producing output.

### Throughput

`generation tokens/s = generated tokens / generation duration`

Higher tokens/s generally means faster response generation.

### Quality

Each response is scored from 1–5 for correctness, instruction following, completeness, and clarity.

## 5. Models

Ollama currently provides Llama 3.2 in 1B and 3B variants, Gemma 3 in 1B/4B/12B/27B variants, and Qwen3 in several sizes including 4B. The selected models are deliberately in the small-model range so that the comparison is realistic for laptop/desktop deployment. See the official model pages linked in the project README.

## 6. Results

Run the benchmark before filling this section. Insert:

- hardware specification
- Ollama version
- model versions/tags
- median total latency
- median generation tokens/s
- median load time
- quality score
- representative failure examples

### Results table

| Model | Median latency (s) | Generation tok/s | Quality / 5 | Model size | Best use |
|---|---:|---:|---:|---:|---|
| Llama 3.2 3B | Measured | Measured | Manual score | ~2 GB Ollama artifact | Fast general assistant |
| Qwen3 4B | Measured | Measured | Manual score | ~2.5 GB Ollama artifact | Reasoning / multilingual |
| Gemma 3 4B | Measured | Measured | Manual score | ~3.3 GB Ollama artifact | General QA / multimodal-capable family |

## 7. Expected trade-off interpretation

Do not rank models from model size alone. The correct conclusion should come from measured throughput plus quality.

A useful deployment decision can be expressed as:

`Utility = quality / latency`

but this is only a decision aid, not a universal scientific metric.

For a privacy-sensitive application, a slightly slower model may be preferable if its quality is materially better. For interactive autocomplete or edge devices, the fastest model may be preferable.

## 8. Privacy

Local inference can reduce exposure of sensitive prompts to external inference providers because inference occurs on the local machine. However, privacy is not automatic: logs, application telemetry, model downloads, OS-level monitoring, backups, and other software can still expose data. An offline deployment should therefore disable unnecessary network access after model installation and document where prompts/results are stored.

## 9. Cost

Cloud APIs commonly charge according to usage or subscription terms. Local inference shifts the cost structure toward hardware ownership, electricity, cooling, storage, and maintenance. For repeated high-volume workloads on existing hardware, local inference can be attractive; for occasional workloads, hosted APIs may be operationally simpler.

## 10. Conclusion

This project demonstrates that choosing an SLM is a systems decision rather than only a model-quality decision. The best model depends on the application's acceptable latency, available hardware, privacy requirements, and cost constraints. The benchmark makes those trade-offs measurable on the target machine.
