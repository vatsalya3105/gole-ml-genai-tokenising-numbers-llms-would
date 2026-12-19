"""
Small experiment comparing token counts for:
1. Normal decimal string (e.g. "123456")
2. Pipe-separated digit pairs (e.g. "12|34|56")
3. Gole PUA string via gole_adapter.toGolePUA() (when Node + gole-core are installed)

Requires: pip install tiktoken
"""

import os
import tiktoken
from gole_adapter import golePairs, toGolePUA

ENCODING_NAME = os.getenv("TIKTOKEN_ENCODING", "cl100k_base")
TEST_NUMBERS = ["7", "42", "1234", "123456", "98765432", "123456789012"]


def run_experiment():
    enc = tiktoken.get_encoding(ENCODING_NAME)
    print(f"Using tokenizer: {ENCODING_NAME}\n")
    print(f"{'Number':<14} {'Decimal':>8} {'Pairs':>8} {'PUA':>8}")
    print("-" * 42)

    for num in TEST_NUMBERS:
        dec_tokens = len(enc.encode(num))
        pair_str = "|".join(golePairs(num))
        pair_tokens = len(enc.encode(pair_str))
        try:
            pua_str = toGolePUA(int(num))
            pua_tokens = str(len(enc.encode(pua_str)))
        except Exception:
            pua_tokens = "n/a"

        print(f"{num:<14} {dec_tokens:>8} {pair_tokens:>8} {pua_tokens:>8}")


if __name__ == "__main__":
    run_experiment()
