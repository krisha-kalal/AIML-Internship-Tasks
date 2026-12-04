# LLM Parameters: Top-p, Top-k, Temperature, Max Tokens, and Tuning Randomness

## LLM Parameters

LLM parameters are settings that control how a Large Language Model generates responses. They influence the selection of words (tokens), response length, randomness, and creativity. These parameters can be adjusted depending on whether we want predictable, focused, creative, or longer responses.

The main parameters covered here are:
- Temperature
- Top-p (Nucleus Sampling)
- Top-k Sampling
- Max Tokens

## Top-p Sampling (Nucleus Sampling)

Top-p sampling limits each next-token choice to the most probable tokens whose combined probability reaches a specified threshold (p). The number of eligible tokens changes at each generation step. Lowering top-p generally reduces response diversity, but it does not guarantee factual accuracy.

### How it works

1. The model calculates the probability of possible next tokens.
2. Tokens are arranged from highest to lowest probability.
3. The model selects the smallest group of tokens whose combined probability reaches the top-p value.
4. Tokens outside this group are excluded.
5. The next token is selected from the remaining candidates.

**Example:** Suppose the model predicts the following probabilities:

| Token | Probability |
|---|---:|
| Apple | 0.40 |
| Mango | 0.30 |
| Orange | 0.20 |
| Banana | 0.10 |

If top-p = 0.70, the model considers Apple and Mango because their combined probability reaches 0.70.
- Lower top-p: Considers a smaller group of likely tokens, usually producing less varied responses.
- Higher top-p: Allows more possible tokens, usually producing more varied responses.

**Common range:** 0 to 1. A value of 1 generally disables top-p filtering.

## Top-k Sampling

Top-k sampling limits the model's next-token selection to the K most probable tokens. Unlike Top-p, which uses a probability threshold, Top-k uses a fixed number of candidate tokens.

### How it works

1. The model calculates probabilities for possible next tokens.
2. It selects the K tokens with the highest probabilities.
3. All other tokens are removed from consideration.
4. The model selects the next token from the remaining candidates.

**Example:** Suppose the model predicts:

| Token | Probability |
|---|---:|
| Apple | 0.40 |
| Mango | 0.30 |
| Orange | 0.20 |
| Banana | 0.10 |

If top-k = 2, only Apple and Mango are considered for the next token.
- Lower top-k: Fewer choices and generally less variation.
- Higher top-k: More choices and potentially more varied responses.

**Example values:** 10, 20, 40, or 50. The suitable value depends on the model and task.

## Temperature

**Temperature** controls the randomness of token selection during text generation. It changes the probability distribution of the next possible tokens.

- **Low Temperature (e.g., 0.2):** Produces more predictable and focused responses by favoring higher-probability tokens.
- **Medium Temperature (e.g., 0.7):** Provides a balance between predictability and creativity.
- **High Temperature (e.g., 1.5):** Produces more varied and creative responses by allowing lower-probability tokens to have a greater chance of selection.

### How it works

Temperature adjusts the model's next-token probability distribution before sampling.

- Lower temperature makes the distribution sharper, giving higher-probability tokens more preference.
- Higher temperature makes the distribution flatter, giving other possible tokens a better chance of being selected.

**Example:** Prompt: "Write a creative opening line for a story about space."

- Temperature = 0.2: "The spacecraft traveled through the vast darkness of space."
- Temperature = 0.7: "Beyond the stars, a small spacecraft began its journey into the unknown."
- Temperature = 1.5: "The stars whispered forgotten secrets as a silver ship danced through the cosmic sea."

These are illustrative examples; actual outputs depend on the model and sampling settings.

Note: A temperature of 0 generally favors the highest-probability token, although exact behavior depends on the model and API.

## Max Tokens

Max Tokens defines the maximum number of tokens that an LLM can generate in its response. It controls the length of the generated output, not its randomness.

### How it works

- A lower token limit produces shorter responses.
- A higher token limit allows longer responses.
- If the model reaches the token limit before completing its answer, the response may be cut off.

**Example:** Prompt: "Explain Artificial Intelligence."

- Max Tokens = 30: The model produces a very short explanation.
- Max Tokens = 150: The model has room to provide a more detailed explanation.
- Max Tokens = 500: The model can generate a much longer explanation.

**Important Points:**

- Tokens are not exactly the same as words. A token can represent a complete word, part of a word, or punctuation.
- Max Tokens does not guarantee that the model will use the entire token limit.
- Different APIs may use names such as `max_tokens`, `max_output_tokens`, or `max_new_tokens`.
- The maximum output limit is different from the model's context window, which includes the input and other information processed by the model.

## Tuning one randomness setting at a time

When experimenting with LLM parameters, it is important to change only one randomness setting at a time while keeping the other settings constant. This helps us understand which parameter caused a change in the generated response.

### Steps to tune parameters

1. **Choose a Prompt:** Start with one fixed prompt that you will use for every experiment.
2. **Set Baseline Values:** Keep the model and all generation settings at their default values.
3. **Change One Parameter:** Adjust only Temperature, Top-p, or Top-k.
4. **Generate Responses:** Run the same prompt again and observe the output.
5. **Compare Results:** Check changes in creativity, predictability, relevance, and consistency.
6. **Repeat:** Try different values and record the results.

### Example Experiment: Temperature

Prompt: "Suggest a creative name for an AI-based chatbot."

| Experiment | Temperature | Other Settings |
|---|---:|---|
| 1 | 0.2 | Kept constant |
| 2 | 0.7 | Kept constant |
| 3 | 1.2 | Kept constant |

Observe how the generated names change as the temperature increases.

### Points to keep in mind while tuning

- Keep the prompt and model the same during comparisons.
- Change only one randomness parameter at a time.
- Keep Top-p and Top-k unchanged when testing Temperature.
- Use the same random seed where the API supports it, but remember that identical outputs are not guaranteed across all systems.
- Repeat tests because sampling can produce different outputs even with identical settings.
- Evaluate the responses based on the task, not just creativity.

---

*Notes | Day 38*