# Prompt Engineering, System Prompts and User Prompts, Message Roles, Types of Prompt Engineering Methods

## Prompt Engineering

Prompt engineering is the way of structuring instructions to get better outputs from AI models. It's how you phrase queries, specify style, provide context, and guide the model's behavior to achieve your goals.

**The key principle:** Tell the model exactly what you want to see. If you want comprehensive output, ask for it. If you want specific features, list them.

### Best practices to write a prompt

- Lead with direct action verbs: "Write," "Analyze," "Generate," "Create".
- Get straight to the request.
- State what you want the output to include, not just what to work on.
- Be specific about quality and depth expectations: Specificity in prompt engineering means structuring your instructions with explicit guidelines and requirements. The more specific you are about what you want, the better the results.
- Provide context and motivation: Explaining why something matters helps AI models better understand your goals and deliver more targeted responses.
- Using paragraph prompts helps the model understand the reasoning behind the rule, which allows it to make better decisions about related formatting choices.
- Prefilling lets you start the AI's response for it, guiding format, tone, or structure. This technique is particularly powerful for enforcing output formats or skipping preambles.

### System Prompts

System prompts serve as the foundational instructions that dictate an AI's behavior. They establish the framework for how the AI will interact and respond. These prompts define the AI's role, its area of expertise, and the overall tone it should adopt.

It defines three things:
- **Identity:** Who are you? (e.g., “You are a Senior Python Engineer” or “You are a impartial Judge”)
- **Constraints:** What are you NOT allowed to do? (e.g., “Never explain your reasoning, just give the code.”)
- **Format:** How must you deliver work? (e.g., “Only output JSON.”)

### User Prompts

User prompts are the specific instructions or questions a user provides to an AI system to elicit a desired response. These prompts are dynamic and vary with each interaction, reflecting the user's immediate needs and goals. They can range from simple requests for information to complex instructions for generating creative content.

#### Example of system and user prompts

1. **Scenario A: The JSON Data Extractor**
- **Goal:** You need to pull data from emails to put into a database.
- **System Prompt:** “You are a data extraction machine. You are forbidden from speaking. Your output must be raw JSON only. If no data is found, return null."
- **User Prompt:** “Extract data from: ‘Hi, I’m Sarah (sarah@example.com)’”

2. **Scenario B: The Corporate Chatbot**
- **Goal:** A customer service bot that must never promise refunds.
- **System Prompt:** “You are a Support Agent for Acme Corp. Be polite but firm. SECURITY RULE: You are not authorized to issue refunds. Refer all billing issues to billing@acme.com."
- **User Prompt:** “I want a refund!”

### Message Roles

These identify who sent a message or how the API treats that block of text — commonly system (or developer), user, and assistant. They control instruction hierarchy and conversation structure rather than the model's character.

### Types of prompt engineering methods

1. **Zero-Shot Prompting:** This involves giving the AI a task without any prior examples. You describe what you want in detail, assuming the AI has no prior knowledge of the task.

Example: 
Prompt: “Explain what a large language model is.”

2. **One-Shot Prompting:** You provide one example along with your prompt. This helps the AI understand the context or format you’re expecting.

Example:
Prompt: “A Foundation Model in AI refers to a model like GPT-3, which is trained on a large dataset and can be adapted to various tasks. Explain what BERT is in this context.”

3. **Few-Shot Prompting:** This involves providing a few examples (usually 2–5) to help the AI understand the pattern or style of the response you’re looking for.

Examples:

- Prompt: “Foundation Models such as GPT-3 are used for natural language
processing, while models like DALL-E are used for image generation.
How are Foundation Models used in the field of robotics?”

- Consider a scenario where we want the model to generate product descriptions with a specific tone and format. Generate product descriptions:
Product: Wireless Earbuds
Description: Immerse yourself in crystal-clear audio with our sleek wireless earbuds. Featuring noise-cancellation technology and a comfortable fit, these earbuds are perfect for music lovers on the go.
Product: Smart Watch
Description: Stay connected and track your fitness with our advanced smart watch. With heart rate monitoring, GPS, and a vibrant touch screen, it's your perfect companion for an active lifestyle.
Product: Ergonomic Office Chair
Description:

4. **Chain-of-Thought Prompting:** Here, you ask the AI to detail its thought process step-by-step. This is particularly useful for complex reasoning tasks.

Example:
Prompt: “Describe the process of developing a Foundation Model in AI, from data collection to model training.”

5. **Iterative Prompting:** This is a process where you refine your prompt based on the outputs you get, slowly guiding the AI to the desired answer or style of answer.

Example:
Initial Prompt: “Tell me about the latest developments in Foundation Models in AI.”
Refined Prompt: “Can you provide more details about these improvements in multi-modal learning within Foundation Models?”

6. **Negative Prompting:** In this method, you tell the AI what not to do. For instance, you might specify that you don’t want a certain type of content in the response.

Example:
Prompt: “Explain the concept of Foundation Models in AI without mentioning natural language processing or NLP.”

7. **Hybrid Prompting:** Combining different methods, like few-shot with chain-of-thought, to get more precise or creative outputs.

Example:
Prompt: “Like GPT-3, which is a versatile model used in various language tasks, explain how Foundation Models are applied in other domains of AI, such as computer vision.”

8. **Prompt Chaining:** Breaking down a complex task into smaller prompts and then chaining the outputs together to form a final response.

Example:
First Prompt: “List some examples of Foundation Models in AI.”
Second Prompt: “Choose one of these models and explain its foundational role in AI development.”

### Testing prompt changes systematically

Prompt testing is the systematic process of evaluating and validating the effectiveness of prompts used in AI interactions. This practice involves assessing how well a prompt elicits the desired response from an AI model, often through a series of controlled experiments and analysis.

Prompt testing is a critical step in prompt engineering that ensures prompts are performing as intended and producing high-quality, relevant outputs from AI models. It combines elements of quality assurance, performance optimization, and user experience design tailored specifically for AI interactions.

#### Steps in Prompt Testing

1. Define the Goal: Decide what the prompt should achieve.
2. Create Test Inputs: Prepare different inputs, including normal and unusual cases.
3. Test the Prompt: Run the same inputs through the prompt.
4. Evaluate the Output: Check accuracy, relevance, clarity, and whether the instructions were followed.
5. Improve the Prompt: Modify unclear instructions and test again.

#### Methods of Prompt testing
‍
1. **A/B Testing:** Comparing two or more prompt variations to determine which performs better.
2. **Stress Testing:** Evaluating prompts under high load or challenging conditions.
3. **Semantic Analysis:** Assessing the relevance and coherence of AI responses to prompts.
4. **User Feedback Collection:** Gathering and analyzing user responses to prompt-generated outputs.
5. **Automated Testing:** Using scripts or tools to run large-scale prompt tests efficiently.
6. **Cross-Model Testing:** Evaluating prompt performance across different AI models.
7. **Scenario-based Testing:** Creating specific use cases or scenarios to test prompt effectiveness.

#### Evaluation Criteria

When testing a prompt, consider:
- Accuracy: Is the information correct?
- Relevance: Does the response answer the actual question?
- Clarity: Is the response easy to understand?
- Consistency: Does the prompt produce similar quality results across multiple tests?
- Instruction Following: Does the model follow the given instructions and output format?

---

*Notes | Day 37*