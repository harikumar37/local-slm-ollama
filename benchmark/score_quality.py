import pandas as pd
from pathlib import Path


INPUT_FILE = Path("results/quality_evaluation.csv")
OUTPUT_FILE = Path("results/quality_evaluation_scored.csv")


df = pd.read_csv(INPUT_FILE)


print("\nQUALITY EVALUATION")
print("=" * 70)

for index, row in df.iterrows():

    print("\n" + "=" * 70)

    print(
        f"Model: {row['model']}"
    )

    print(
        f"Prompt: {row['prompt_id']}"
    )

    print(
        f"Category: {row['category']}"
    )

    print("\nResponse:")
    print("-" * 70)

    print(
        row["response"]
    )

    print("-" * 70)

    print(
        "\nScore this response from 1 to 5:"
    )

    correctness = int(
        input("Correctness: ")
    )

    instruction = int(
        input("Instruction following: ")
    )

    completeness = int(
        input("Completeness: ")
    )

    clarity = int(
        input("Clarity: ")
    )

    quality = (
        correctness
        + instruction
        + completeness
        + clarity
    ) / 4


    df.loc[index, "correctness"] = correctness
    df.loc[index, "instruction_following"] = instruction
    df.loc[index, "completeness"] = completeness
    df.loc[index, "clarity"] = clarity
    df.loc[index, "quality_score"] = round(
        quality,
        2
    )


df.to_csv(
    OUTPUT_FILE,
    index=False
)


print("\n" + "=" * 70)

print(
    f"Saved scored results to: {OUTPUT_FILE}"
)