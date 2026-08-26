# Quality evaluation rubric

Use the same 12 prompts for all three models. Score every model from 1–5 on:

- **Correctness:** Is the answer factually/logically correct?
- **Instruction following:** Did it obey constraints such as word count, bullets, or format?
- **Completeness:** Did it cover the important parts without omissions?
- **Clarity:** Is it concise, readable, and well structured?

For each model:

`Quality Score = mean(Correctness, Instruction Following, Completeness, Clarity)`

Recommended process:
1. Hide the model name while scoring if possible.
2. Score every response independently.
3. Use the same rubric for all models.
4. Report the mean score and notable failure cases.
5. Do not claim benchmark quality results until the benchmark has actually been run.
