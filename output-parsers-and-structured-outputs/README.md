# Output Parsers and Structured Output

## Output Parsers

LLMs often generate text that is unstructured or inconsistent. Output parsers help convert this raw text into structured formats, ensuring our applications can reliably interpret and use the results. LangChain provides different output parsers to convert model responses into formats such as strings, lists, JSON, and Pydantic objects.

## model.with_structured_output(MySchema)

with_structured_output() connects a chat model with a predefined schema that describes the expected output. Instead of relying only on prompt instructions, we provide a blueprint that specifies the fields, data types, and descriptions the model should follow.

There are three common ways to define this schema:
1. **TypedDict:** Defines the expected fields and their types using Python type hints. Does not perform runtime validation.
2. **Pydantic:** Defines fields and types using a class, with automatic validation of the model-generated output.
3. **JSON Schema:** Defines the expected structure using a dictionary. Does not automatically validate the returned dictionary.

### Syntax

```python
with_structured_output(
    self,
    schema: dict[str, Any] | type,
    *,
    include_raw: bool = False,
    **kwargs: Any
)
```

### Parameters of with_structured_output

- schema: Defines the expected output structure using a Pydantic class, TypedDict, or JSON Schema.
- include_raw: If False, returns only the parsed output. If True, returns the raw model response, parsed output, and parsing error.
- kwargs: Additional model-specific arguments supported by the integration.

### 1. TypedDict

TypedDict defines the expected structure of a dictionary using type hints.

```python
from typing import TypedDict
from langchain.output_parsers import TypedDictOutputParser
class User(TypedDict):
    name: str
    email: str
parser = TypedDictOutputParser(dict_schema=User)
instructions = parser.get_format_instructions()
print(instructions)
```

The output is a Python dictionary. Its values are not automatically validated at runtime.

### 2. Pydantic

Pydantic uses Python classes to define a schema and validates the returned data against the specified types and constraints.

```python
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
class Product(BaseModel):
    name: str = Field(..., description="Name of the product")
    price: float = Field(..., description="Price in USD")
parser = PydanticOutputParser(pydantic_object=Product)
format_instructions = parser.get_format_instructions()
print(format_instructions)
```

The output is a Pydantic object. Pydantic validates the returned fields and their values.

### include_raw=True

By default, include_raw=False, which returns only the parsed result.
When include_raw=True, the response contains three fields:
- raw: Original model response (AIMessage).
- parsed: Structured output, usually a Pydantic object or dictionary.
- parsing_error: Any error encountered while parsing; otherwise, None.

```python
structured_model = model.with_structured_output(Joke, include_raw=True)
response = structured_model.invoke("Name of a product.")
print(response["raw"])
print(response["parsed"])
print(response["parsing_error"])
```

This is useful when we need both the structured result and the original model response, including metadata such as token usage.

### 3. JSON Schema

JSON Schema defines the expected output using a Python dictionary. It describes the fields, data types, and required properties.

```python
from langchain.output_parsers import JsonSchemaOutputParser
schema = {
    "type": "object",
    "properties": {
        "question": {"type": "string"},
        "answer": {"type": "string"}
    },
    "required": ["question", "answer"]
}
parser = JsonSchemaOutputParser(schema=schema)
print(parser.get_format_instructions())
```

The output is a dictionary, but unlike Pydantic, it is not automatically validated by a Pydantic model.

### Why class names, docstrings, and field descriptions matter to the model

- **Class name:** Helps the model understand what type of information the schema represents.
- **Docstring:** Explains the overall purpose of the schema.
- **Field descriptions:** Explain what information each field should contain.

Clear descriptions help the model understand the expected output and provide more accurate structured responses.

with_structured_output() depends on the provider and model integration supporting structured output or tool calling. It guides or constrains generation, but does not guarantee factual correctness. Pydantic validates data types and constraints, not whether the generated information is true.

## OutputFixingParser

OutputFixingParser is used when a model generates output that does not match the format expected by an output parser. It wraps an existing parser and uses another model call to correct the formatting when parsing fails.

### Example

```python
from langchain_classic.output_parsers import OutputFixingParser
from langchain_core.output_parsers import PydanticOutputParser
base_parser = PydanticOutputParser(pydantic_object=Joke)
fixing_parser = OutputFixingParser.from_llm(
    llm=model,
    parser=base_parser,
    max_retries=2
)
result = fixing_parser.parse(
    '{"setup": "Why did the computer rest?", "punchline": "It needed a byte.", "rating": "8"}'
)
print(result)
```

- parser: The original parser used to validate and parse the response.
- llm: Model used to correct invalid output.
- max_retries: Maximum number of correction attempts.

If parsing fails, the fixing model receives the malformed output, formatting instructions, and parsing error to generate a corrected response.

OutputFixingParser belongs to langchain-classic, so install it using "pip install -U langchain-classic". It is different from with_structured_output(), which applies a schema directly to a supported chat model. Prefer model-level structured output when the provider supports it.

---

*Notes | Day 42*