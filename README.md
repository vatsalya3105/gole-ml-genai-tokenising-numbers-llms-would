# Tokenising Numbers for LLMs — Would Pairs Help?

This project is part of my research for the eSetu Solutions Round 2 assignment (Question 3).

I wanted to understand how LLM tokenizers handle numbers and whether grouping numbers into two-digit pairs, like the Gole number system, can make any difference.

I compare normal decimal numbers, two-digit pairs and Gole PUA characters using Python and tiktoken.

## What's in This Repo

- `docs/literature-summary.md` — Research summary about how current LLM tokenizers handle numbers, including four references, my observations and possible improvements.
- `compare_tokens.py` — Python experiment that compares token counts for normal decimal numbers, pipe-separated digit pairs and Gole PUA characters.
- `gole_adapter.py` — Python adapter that calls functions from the official Gole Node.js package.
- `generate_vectors.js` — Node.js script for generating expected outputs from the official Gole package.
- `.env.example` — Example environment variables without any private information.

## Gole Package and Python

The official JavaScript package used in this project is:

`@gole-number-system/gole-core`

I could not find an official Python package listed in the available documentation. So, I use a small Python adapter to call the official Node.js package instead of creating my own Gole conversion mappings.

The adapter is intended to use these functions:

- `toGole()`
- `golePairs()`
- `goleCount()`
- `fromGole()`
- `toGolePUA()`

The actual function exports should be checked against the installed package before running the experiment.

## Setup

First, install Node.js and Python on your computer.

Install the official Gole package:

```bash
npm install @gole-number-system/gole-core
```

Install the Python dependency:

```bash
pip install tiktoken
```

## Run the Experiment

Generate the expected Gole outputs:

```bash
node generate_vectors.js
```

Run the token comparison:

```bash
python compare_tokens.py
```

The experiment compares token counts using the selected tiktoken encoding. The default encoding is `cl100k_base`.

The script also saves the comparison results in:

`tokenization_results.csv`

## Important Note

The token counts show how the selected tokenizer handles each representation. They do not prove that a model trained with Gole tokens will perform better at arithmetic.

More testing is needed to understand whether Gole digit pairs can improve number handling, mathematical operations or long-number copying.

## Future Work

- Test more numbers with different lengths.
- Compare token counts across different tokenizer versions.
- Test arithmetic operations using both representations.
- Study how models handle long numbers and numerical patterns.
- Explore whether training with Gole digit pairs can improve performance.

## Conclusion

This project is an initial study of number tokenisation. My aim is to understand whether representing numbers in two-digit pairs can be useful for language models and whether it offers any real advantage over normal decimal numbers.
