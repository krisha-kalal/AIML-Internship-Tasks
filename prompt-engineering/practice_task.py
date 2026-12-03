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

few_shot = """Classify emails into Billing, Technical, or General category. 
Email: I need a refund for last month's invoice.
Category: Billing
Email: Getting a 500 error on login.
Category: Technical
Email: What are your support hours?
Category: General
Email: """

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
        contents=f"{few_shot}{i}\nCategory:"
    )

    print("Email:", i)
    print("With bare instruction:", prompt1.text)
    print("With system role prompt:", prompt2.text)
    print("With few-shot:", prompt3.text)