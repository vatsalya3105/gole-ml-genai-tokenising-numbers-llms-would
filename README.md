# Tokenising Numbers for LLMs — Would Pairs Help?

This is my research and experiment plan for eSetu Solutions Round 2 (Question 3). I looked into how modern LLM tokenizers split numbers, compared token counts for plain decimal numbers vs. digit pairs (and Gole PUA strings), and argued whether base-100 grouping actually helps with arithmetic or long IDs.

## What's in This Repo
- `docs/literature-summary.md` — summary of how current LLM tokenizers handle numbers (4 cited sources), my conclusion, and the next experiment I would run.
- `compare_tokens.py` — a short script using `tiktoken` to compare token counts across plain decimal, pipe-separated digit pairs (`12|34|56`), and Gole PUA strings generated via `@gole-number-system/gole-core`.
- `gole_adapter.py` — a thin Python adapter mirroring `gole-core`'s function names (`toGole`, `golePairs`, `goleCount`, `fromGole`, `toGolePUA`).
- `generate_vectors.js` — a small Node script that writes expected `gole-core` outputs to JSON so the Python adapter can be cross-checked against the official package.
- `.env.example` — placeholder environment variables (no secrets committed).

## Gole Packages & Python Note
- Official JS package: `@gole-number-system/gole-core` (used for `toGole`, `golePairs`, `goleCount`, `fromGole`, and `toGolePUA`, which maps pairs to private-use characters `U+E441`–`U+E4A4`).
- **Note on Python:** There is no official Python package listed yet on eSetu's docs, so `gole_adapter.py` wraps calls to the official Node package instead of re-implementing any mappings or inventing codepoints.

## Setup
```bash
npm install @gole-number-system/gole-core
pip install tiktoken
node generate_vectors.js
python compare_tokens.py
