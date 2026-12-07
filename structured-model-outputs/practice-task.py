from pydantic import BaseModel, ValidationError
import os
from groq import Groq
from dotenv import load_dotenv

class CalendarEvent(BaseModel):
    name: str
    date: str
    participants: list[str]

good_dict = {
    "name": "Team Meeting 1",
    "date": "15 November 2026",
    "participants": ["Taylor", "Brent", "Jennie", "Megan"]
}

bad_dict = {
    "name": "Team Meeting 2",
    "date": "10 December 2026",
    "participants": ["Brent", "Megan", 123, 345] 
}

try:
    print("Good dictionary validated successfully:")
    print(CalendarEvent(**good_dict))
except ValidationError as e:
    print("Error occurred while validating good dictionary:")
    print(e)

try:
    print("Bad dictionary validated successfully:")
    print(CalendarEvent(**bad_dict))
except ValidationError as e:
    print("Error occurred while validating bad dictionary:")
    print(e)

sentence = "Schedule a project meeting on 20 December 2026 with Jake and Niki."

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
response = client.chat.completions.create(
    messages=[{"role": "system", "content": "Extract calendar event details from the given sentence."}, 
              {"role": "user", "content": sentence}],
    model="openai/gpt-oss-120b",
    response_format={
        "type": "json_schema",
        "json_schema": {"name": "calendar_event", "schema": CalendarEvent.model_json_schema()}
    }
)
print("\nExtracted Event:")
print(CalendarEvent.model_validate_json(response.choices[0].message.content))