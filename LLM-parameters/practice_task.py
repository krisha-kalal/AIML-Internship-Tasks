from openai import OpenAI
client = OpenAI()
prompt = "Explain LLM parameters in simple words."

print("Temperature 0")
for i in range(5):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    print(f"\nRun {i+1}:")
    print(response.choices[0].message.content)

print("\nTemperature 1")
for i in range(5):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=1
    )
    print(f"\nRun {i+1}:")
    print(response.choices[0].message.content)

print("\nLower max tokens")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
    max_completion_tokens=10
)

print(response.choices[0].message.content)
print("Finish reason:", response.choices[0].finish_reason)