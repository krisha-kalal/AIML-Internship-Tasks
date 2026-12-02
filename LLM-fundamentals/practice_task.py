## tokens: a token is small unit of text that a model processes.
## context_window: a context window is the maximum number of tokens a model can process at once.
## next_token_prediction: next-token prediction refers to the process of predicting the next token in a sequence based on the previous tokens to generate a response.

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how does an LLM work."
)

print("Response:", response.text)
print("Token count in the generated response:", response.usage_metadata.candidates_token_count)