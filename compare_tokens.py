"""
Experiment comparing token counts for:
1. Normal decimal numbers
2. Pipe-separated Gole digit pairs
3. Gole PUA representation

Uses the official Gole adapter and tiktoken.
"""

import os
import csv
import random
import tiktoken

from gole_adapter import golePairs, toGolePUA


ENCODING_NAME = os.getenv("TIKTOKEN_ENCODING", "cl100k_base")

# Generate 1,000 reproducible test numbers with different lengths.
random.seed(42)

TEST_NUMBERS = [
    str(random.randint(0, 9)),
    str(random.randint(10, 99)),
]

for _ in range(998):
    length = random.randint(1, 18)
    first_digit = str(random.randint(1, 9))
    remaining_digits = "".join(
        str(random.randint(0, 9))
        for _ in range(length - 1)
    )
    TEST_NUMBERS.append(first_digit + remaining_digits)


def run_experiment():

    enc = tiktoken.get_encoding(ENCODING_NAME)

    results = []

    print(f"Using tokenizer: {ENCODING_NAME}")
    print(f"Total test numbers: {len(TEST_NUMBERS)}\n")

    print(
        f"{'Number':<20}"
        f"{'Decimal':>10}"
        f"{'Pairs':>10}"
        f"{'PUA':>10}"
    )

    print("-" * 50)

    for num in TEST_NUMBERS:

        # Normal decimal representation
        decimal_tokens = len(enc.encode(num))

        # Gole digit pairs
        try:
            pairs = golePairs(num)
            pair_string = "|".join(str(pair) for pair in pairs)
            pair_tokens = len(enc.encode(pair_string))

        except Exception as error:
            print(f"Pair conversion failed for {num}: {error}")
            pair_tokens = None

        # Gole PUA representation
        try:
            pua_string = toGolePUA(int(num))
            pua_tokens = len(enc.encode(str(pua_string)))

        except Exception as error:
            print(f"PUA conversion failed for {num}: {error}")
            pua_tokens = None

        results.append({
            "number": num,
            "decimal_tokens": decimal_tokens,
            "pair_tokens": pair_tokens,
            "pua_tokens": pua_tokens,
        })

        print(
            f"{num:<20}"
            f"{decimal_tokens:>10}"
            f"{str(pair_tokens if pair_tokens is not None else 'N/A'):>10}"
            f"{str(pua_tokens if pua_tokens is not None else 'N/A'):>10}"
        )

    # Save individual results
    with open("tokenization_results.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "number",
                "decimal_tokens",
                "pair_tokens",
                "pua_tokens",
            ],
        )

        writer.writeheader()
        writer.writerows(results)

    # Calculate average token counts
    print("\nAVERAGE TOKEN COUNTS")

    for column in [
        "decimal_tokens",
        "pair_tokens",
        "pua_tokens",
    ]:

        values = [
            row[column]
            for row in results
            if row[column] is not None
        ]

        if values:
            average = sum(values) / len(values)
            print(f"{column}: {average:.2f}")

        else:
            print(f"{column}: No valid results")

    print("\nResults saved to tokenization_results.csv")


if __name__ == "__main__":
    run_experiment()
