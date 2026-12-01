# LLM, Tokens, Context Window

## LLM (Large Language Models)

An LLM is a type of artificial intelligence model trained on massive amounts of text data — from books, articles, code, and websites. Using this training, it learns patterns of human language and can generate coherent, context-aware responses.

It uses deep learning techniques, specifically neural networks with billions of parameters, to predict and produce coherent text, answer questions, translate languages, write code, and perform various other language-based tasks.

### How does an LLM work?

1. **Input:** The user provides a prompt or a question.

2. **Tokenization:** The input text is converted into smaller units called tokens.

3. **Embedding:** Tokens are converted into numerical vector representations.

4. **Processing:** The Transformer architecture processes the tokens using mechanisms such as self-attention to understand their relationships and context.

5. **Prediction:** The model predicts the probability of the next token based on the previous context.

6. **Generation:** Tokens are generated one after another until the response is complete or a stopping condition is reached.

### Context Window

An LLM's context window refers to the maximum amount of information, measured in tokens, that the model can process in a single interaction or request.

- **Token Limit:** The context window has a maximum token capacity. Tokens include the input prompt, conversation history, retrieved documents, and sometimes the generated response.

- **Limited Capacity:** If the information provided exceeds the model's context window, the entire input cannot be processed at once. The system may need to truncate, summarize, or select relevant information.

- **Not Permanent Memory:** The context window is not the same as the model's long-term memory. It represents the information available to the model for its current processing.

- **Model Differences:** Different models have different context window sizes, and these limits can vary between model versions.

## Tokens and Tokenization

Tokens are the smallest units of text that LLMs process. LLMs do not read words or sentences. They operate on numbers, and tokens are the bridge between text and numbers. Every input you send and every output you receive is measured in tokens.

Neural networks cannot process text directly. This conversion is called tokenization.

# Inference
# Halucination
# Pre-training
# Post-training
# Base model