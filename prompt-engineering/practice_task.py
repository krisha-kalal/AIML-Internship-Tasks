from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()

emails = [
    "I was charged twice for my subscription.",
    "My account is not opening. I keep getting an error.",
    "Can you tell me your working hours?",
    "I want a refund for my last payment.",
    "The application crashes whenever I upload a file."
]

for i in emails:
    prompt1 = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Classify this email into Billing, Technical, or General category: {i}",
    )

    prompt2 = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction="You are a customer support email classifier. Classify emails into Billing, Technical, or General category. Reply only with the category."
        ),
        contents=i
    )

    prompt3 = client.models.generate_content(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        system_instruction="Classify into Billing, Technical, or General."
    ),
    contents=[
        types.Content(role="user", parts=[types.Part.from_text(text="I need a refund for last month's invoice.")]),
        types.Content(role="model", parts=[types.Part.from_text(text="Billing")]),
        types.Content(role="user", parts=[types.Part.from_text(text="Getting a 500 error on login.")]),
        types.Content(role="model", parts=[types.Part.from_text(text="Technical")]),
        types.Content(role="user", parts=[types.Part.from_text(text="What are your support hours?")]),
        types.Content(role="model", parts=[types.Part.from_text(text="General")]),
        types.Content(role="user", parts=[types.Part.from_text(text=i)]),
    ])

    print("Email:", i)
    print("With bare instruction:", prompt1.text)
    print("With system role prompt:", prompt2.text)
    print("With few-shot:", prompt3.text)