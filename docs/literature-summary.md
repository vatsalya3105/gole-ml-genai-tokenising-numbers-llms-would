Literature Summary: How LLM Tokenizers Handle Numbers

1. How Numbers Are Tokenised Today (4 Sources)

Modern LLMs use tokenizers to break text into smaller pieces called tokens. Most tokenizers are designed mainly for normal text, not specifically for mathematics. Because of this, numbers can be divided into different groups instead of being treated as complete numbers.

1. OpenAI tiktoken (cl100k_base): OpenAI’s tokenizer can divide numbers into groups of up to three digits before matching them with its vocabulary. For example, a number like 123456 may be divided into smaller parts. The exact number of tokens depends on the tokenizer and its vocabulary. This can make number handling less consistent.
    Source: OpenAI tiktoken repository
    https://github.com/openai/tiktoken
2. Single-digit tokenisation: Some research has explored representing each digit as a separate token. This makes the position of every digit clearer and can help models understand the structure of numbers. It may be useful for arithmetic because digits in the same place value can be aligned more consistently. However, it can also increase the total number of tokens.
    Source: Singh and Strouse, Tokenization Counts: The Impact of Tokenization on Arithmetic in Frontier LLMs, 2024.
    https://arxiv.org/abs/2402.14903
3. Why tokenisation affects arithmetic: Singh and Strouse explain that the way numbers are divided into tokens can affect how well language models perform arithmetic. When digits are grouped inconsistently, it can become harder for a model to recognise their place values. Using a more consistent number representation may help with these tasks.
    Source: Singh and Strouse, 2024.
    https://arxiv.org/abs/2402.14903
4. How language models understand numbers: Wallace et al. studied how language models represent numerical information. Their research showed that language models can learn some information about numbers, but their understanding is not always precise. The way numbers are represented can affect how well a model handles numerical information.
    Source: Wallace et al., Do NLP Models Know Numbers? Probing Numeracy in Embeddings, 2019.
    https://arxiv.org/abs/1909.07940

2. Would Base-100 Digit Pairs (Like Gole) Help?

I think representing numbers using two-digit pairs could be useful in some situations.

Where it may help:

For long identification numbers, tracking numbers and fixed-length codes, grouping digits into pairs can give the number a more organised structure. For example, 123456 can be represented as 12|34|56. Every group contains two digits, so the number is divided in a consistent way.

This can make it easier to identify and compare different parts of a long number. It may also reduce token usage compared to representing every digit separately, but the actual token count needs to be tested.

Where it may not help:

For arithmetic, using two-digit pairs alone does not mean that the model will automatically become better at maths. The model still needs to understand how these pairs work and how to perform calculations using them.

Gole PUA characters (private-use Unicode characters) may also be divided into multiple tokens by an existing tokenizer because it may not have dedicated tokens for them. So, simply converting numbers into Gole PUA characters does not guarantee fewer tokens.

My takeaway:

I feel that the base-100 representation is an interesting approach for handling long numbers and codes. However, it needs proper tokenizer support or suitable model training to be useful. I would like to compare normal decimal numbers, two-digit pairs and Gole PUA characters to see which representation actually uses fewer tokens.

3. Experiment I Would Run Next

The next experiment I would try is to generate 1,000 random numbers with different lengths, from 1 to 18 digits.

1. I would convert these numbers into Gole digit pairs and Gole PUA characters using the official @gole-number-system/gole-core package.
2. I would use the Python tiktoken library with cl100k_base and o200k_base to compare three representations:
    * Normal decimal numbers, such as 123456.
    * Two-digit pairs separated by a pipe symbol, such as 12|34|56.
    * Gole PUA characters generated using toGolePUA().
3. I would record the token count for each representation and calculate the average token usage. This would help me understand whether using Gole pairs actually reduces the number of tokens.
4. In a later experiment, I would also like to test a small open-source language model with dedicated Gole tokens. I would compare its performance on basic addition and copying long numbers with the normal decimal representation.

I would check both token usage and accuracy because using fewer tokens does not automatically mean better mathematical performance.

Conclusion:

From my research, I understand that the way numbers are divided into tokens can affect how an LLM handles them. Two-digit pairs like Gole may provide a more consistent way to represent numbers, especially long numbers and IDs. But for mathematical calculations, the model also needs proper training to understand the new representation. I would like to test this approach further before deciding whether it is actually better than normal decimal numbers.
