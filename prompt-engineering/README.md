# Prompt Engineering, System Prompts and User Prompts, Message Roles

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

### User Prompts

User prompts are the specific instructions or questions a user provides to an AI system to elicit a desired response. These prompts are dynamic and vary with each interaction, reflecting the user's immediate needs and goals. They can range from simple requests for information to complex instructions for generating creative content.

### Message Roles

These identify who sent a message or how the API treats that block of text—commonly system (or developer), user, and assistant. They control instruction hierarchy and conversation structure rather than the model's character.

### Types of prompt engineering methods

1. **Zero-Shot Prompting:** This involves giving the AI a task without any prior examples. You describe what you want in detail, assuming the AI has no prior knowledge of the task.

2. **One-Shot Prompting:** You provide one example along with your prompt. This helps the AI understand the context or format you’re expecting.

3. **Few-Shot Prompting:** This involves providing a few examples (usually 2–5) to help the AI understand the pattern or style of the response you’re looking for.

4. **Chain-of-Thought Prompting:** Here, you ask the AI to detail its thought process step-by-step. This is particularly useful for complex reasoning tasks.

5. **Iterative Prompting:** This is a process where you refine your prompt based on the outputs you get, slowly guiding the AI to the desired answer or style of answer.

6. **Negative Prompting:** In this method, you tell the AI what not to do. For instance, you might specify that you don’t want a certain type of content in the response.

7. **Hybrid Prompting:** Combining different methods, like few-shot with chain-of-thought, to get more precise or creative outputs.

8. **Prompt Chaining:** Breaking down a complex task into smaller prompts and then chaining the outputs together to form a final response.