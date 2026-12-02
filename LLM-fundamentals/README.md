# LLM, LLM Fundamentals

## LLM (Large Language Models)

An LLM is a type of artificial intelligence model trained on massive amounts of text data — from books, articles, code, and websites. Using this training, it learns patterns of human language and can generate coherent, context-aware responses.

It uses deep learning techniques, specifically neural networks with billions of parameters, to predict and produce coherent text, answer questions, translate languages, write code, and perform various other language-based tasks.

## How do LLM's work

1. **Tokenization:** The input text is divided into smaller units called tokens.
2. **Embeddings:** Each token is converted into a numerical vector called an embedding, which represents its meaning and relationships with other tokens.
3. **Transformer Architecture:** The tokens pass through multiple Transformer blocks that process their relationships using self-attention and feed-forward networks.
4. **Self-Attention:** Self-attention helps the model understand relationships between tokens by determining which tokens are important to each other.
5. **Next-Token Prediction:** The LLM predicts the next token based on the previous tokens.

### Pre-training

1. **Data collection and data preprocessing**

The first step in training an LLM is gathering as much high-quality text as possible. The goal is to create a massive and diverse dataset containing a wide range of human knowledge. However, raw web data is noisy — containing spam, duplicates and low quality content — so preprocessing is essential. Once cleaned, the text corpus is ready for tokenization.

2. **Tokenization**

Before a neural network can process text, it must be converted into numerical form. This is done through tokenization, where words, subwords, or characters are mapped to unique numerical tokens.

3. **Neural Network Training**

Once the text is tokenized, the neural network learns to predict the next token based on its context.

A neural network consists of 2 key parts:
**Parameters (weights):** the learned numerical values from training.
**Architecture (mathematical expression):** the structure defining how the input tokens are processed to produce outputs.

Initially, the model’s predictions are random, but as training progresses, it learns to assign probabilities to possible next tokens.

When the correct token is identified, the model adjusts its billions of parameters through backpropagation — an optimization process that reinforces correct predictions by increasing their probabilities while reducing the likelihood of incorrect ones. This process is repeated billions of times across massive datasets.

### Base model — the output of pre-training

At this stage, the base model has learned:
- How words, phrases and sentences relate to each other
- Statistical patterns in a training data

However, base models are not yet optimised for real-world tasks. We can think of them as an advanced autocomplete system — they predict the next token based on probability, but with limited instruction-following ability.

### Post-training / Finetuning — making the model useful

Base models are raw and unrefined. To make them helpful, reliable, and safe, they go through post-training, where they are fine-tuned on smaller, specialised datasets.

Because the model is a neural network, we “program” it implicitly by training it on structured labeled datasets that represent examples of desired interactions.

#### How post-traning works

Specialised datasets are created, consisting of structured examples on how the model should respond in different situations. Some types of post training include:

- **Instruction/conversation fine tuning:** To teach the model to follow instructions, be task oriented, engage in multi-turn conversations, follow safety guidelines and refuse malicious requests, etc.

- **Domain specific fine tuning:** Adapt the model for specialised fields like medicine, law and programming.

Post training also introduces special tokens — symbols that were not used during pre-training (to help the model understand the structure of interactions). These tokens signal where a user’s input starts and ends and where the AI’s response begins, ensuring that the model correctly distinguishes between prompts and replies.

### Inference — how the model generates new text

Inference can be performed at any stage, even midway through pre-training, to evaluate how well the model has learned.

When given an input sequence of tokens, the model assigns probabilities to all possible next tokens based on patterns it has learned during training. Instead of always choosing the most likely token, it samples from this probability distribution — where higher-probability tokens are more likely to be selected.

This process repeats iteratively, with each newly generated token becoming part of the input for the next prediction. 

Token selection is stochastic and the same input can produce different outputs. Over time, the model generates text that wasn’t explicitly in its training data but follows the same statistical patterns.

### Hallucinations — when LLMs generate false info

Hallucinations happen because LLMs do not “know” facts — they simply predict the most statistically likely sequence of words based on their training data.

When asked about an unknown person, the model does not default to “I don’t know” because this pattern was not reinforced during training. Instead, it generates its best guess, often leading to fabricated information.

#### How to reduce hallucinations

1. Saying “I don’t know”
2. Doing a web search

### Context Window

A context window is the maximum number of tokens a model can consider as context during a model invocation. 

If a model has a 128K-token context window, its context can contain up to approximately 128,000 tokens, subject to the model and application’s specific limits. The actual input and output limits may also depend on the model and the API or application using it. Input and output share one fixed budget so spend it on what matters the most between the two.

---

*Notes | Day 36*