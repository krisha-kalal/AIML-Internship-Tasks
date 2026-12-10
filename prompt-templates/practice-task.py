from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    input_variables=["input_language", "output_language", "text"],
    template="Translate the following text from {input_language} to {output_language}:\n{text}"
)

response = template.invoke({
    "input_language": "English",
    "output_language": "Spanish",
    "text": "Hello, how are you?"
})

print(response)