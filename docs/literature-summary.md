# Literature Summary: How LLM Tokenizers Handle Numbers

## 1. How Numbers Are Tokenised Today (4 Sources)
Modern LLMs generally use subword tokenizers like Byte-Pair Encoding (BPE), which were built for text rather than math. Because of that, numbers get split inconsistently:

1. **Multi-digit BPE chunking (OpenAI `tiktoken` / `cl100k_base`):** OpenAI's BPE tokenizers pack up to 3 digits into a single token depending on frequency in training data, so `123456` might become 2 tokens while `1234567` splits unevenly across place values. (Source: OpenAI `tiktoken` repository, https://github.com/openai/tiktoken)
2. **Single-digit tokenization (Llama 2):** Research showed that splitting every digit into its own token forces consistent place-value alignment and generally helps arithmetic compared to arbitrary multi-digit chunks, even though it uses more tokens per number. (Source: Touvron et al., *Llama 2: Open Foundation and Fine-Tuning Chat Models*, 2023, https://arxiv.org/abs/2307.09288)
3. **Why tokenization hurts arithmetic:** Singh and Strouse found that left-to-right BPE chunking breaks alignment between digits of the same place value, making even simple addition harder unless numbers are tokenized consistently (such as right-to-left or single-digit). (Source: Singh & Strouse, *Tokenization Counts: The Impact of Tokenization on Arithmetic in Frontier LLMs*, 2024, https://arxiv.org/abs/2402.14903)
4. **General number representation limits:** Wallace et al. showed early on that pretrained language models struggle with extrapolation and exact numeric magnitude because subword embeddings don't inherently encode base-10 arithmetic structure. (Source: Wallace et al., *Do NLP Models Know Numbers? Probing Numeracy in Embeddings*, 2019, https://arxiv.org/abs/1909.07940)

## 2. Would Base-100 Digit Pairs (Like Gole) Help?
- **Where it likely helps:** For **long IDs, tracking numbers, and fixed-length codes**, grouping into consistent 2-digit pairs cuts token count roughly in half compared to single-digit tokenization and removes the random 1–3 digit chunking you get from BPE. Every position stays aligned (2 decimal digits per pair).
- **Where it is trickier:** For **arithmetic**, raw Gole PUA characters (`U+E441`–`U+E4A4`) alone will probably *hurt* an off-the-shelf LLM unless the model is actually trained or fine-tuned on them—because standard tokenizers don't have those private-use characters in their vocabulary, they will typically split a single PUA character into multiple UTF-8 byte tokens, making it worse than decimal.
- **Takeaway:** Base-100 pairs are a neat idea *only if* each of the 100 Gole digits has its own dedicated single token in the tokenizer vocabulary (or if paired cleanly during fine-tuning). Dropping raw PUA text into an existing model without updating its tokenizer won't save tokens.

## 3. Experiment I Would Run Next
1. Generate 1,000 random integers (lengths 2, 4, 6, 8, and 12 digits) and convert them to Gole PUA using `@gole-number-system/gole-core`'s `toGolePUA()`.
2. Run `compare_tokens.py` using `tiktoken` (`cl100k_base` and `o200k_base`) to measure exact average token counts across: (a) raw decimal, (b) pipe-separated pairs (`12|34|56`), and (c) raw Gole PUA.
3. Fine-tune a small open model (like a 1B–3B parameter LLM) with 100 dedicated Gole tokens added to its vocabulary, and compare exact-match accuracy on 4–8 digit addition and ID copying against standard decimal tokenization.
