# Structured Model Outputs: JSON Mode, Schema-Enforced Structured Outputs, Defining a Schema, ValidationErrors, Limitations

## Structured Model Outputs

**Structured Model Outputs** allow an LLM to generate responses in a predefined format, usually JSON, instead of returning free-form text. They are useful when we want AI-generated data to follow a specific structure that can be easily processed by Python applications, APIs, and databases.

For example, instead of generating a normal sentence about an event, we can ask the model to return which makes it easier to extract and use individual fields from any response:

```json
{
    "name": "Team Meeting 1",
    "date": "2026-12-10",
    "participants": ["Taylor", "Brent"]
}
```

### JSON Mode

JSON Mode ensures that the model returns valid JSON, but it does not guarantee that the response follows a particular structure or contains all the required fields.

### Schema-Enforced Structured Outputs

Structured Outputs use a predefined JSON Schema to ensure that the generated response follows the specified structure, including required fields and data types supported by the schema.

**Note:** Both JSON Mode and Structured Outputs are used to generate JSON responses, but they provide different levels of control.

### Difference

| JSON Mode | Structured Outputs |
|---|---|
| Ensures valid JSON output. | Ensures output follows a defined schema. |
| Does not guarantee required fields. | Enforces required fields and supported types. |
| Provides less control over the response structure. | Provides more control over the response structure. |
| Requires additional validation when a specific structure is needed. | Reduces the need for separate structural validation. |

**Example:** Suppose we want to extract event details containing `name`, `date`, and `participants`.
- JSON Mode may return valid JSON but could omit a required field or use an unexpected structure.
- Structured Outputs can enforce the defined schema so that the response follows the expected format.

## Defining a schema using Pydantic BaseModel

Pydantic is a Python library used for data validation and defining structured data using Python type hints. It provides BaseModel, which allows us to define a schema by creating a Python class and declaring its fields and data types.

### Example

```python
from pydantic import BaseModel
class CalendarEvent(BaseModel):
    name: str
    date: str
    participants: list[str]
```

Here:
- `CalendarEvent` is the model (schema).
- `name` and `date` must be a string.
- `participants` must be a list of strings.

### Creating an object

```python
event = CalendarEvent(
    name="Team Meeting 1",
    date="2026-12-10",
    participants=["Taylor", "Brent"]
)
print(event)
print(event.name)
```

Pydantic validates the provided data and creates a model instance.

### Converting the model into JSON

Pydantic provides methods to convert model data into dictionaries and JSON strings.
- `model_dump()` converts the model into a Python dictionary.
- `model_dump_json()` converts the model into a JSON string.

### Using Pydantic with structured outputs

OpenAI's Python SDK supports defining structured response formats using Pydantic models. Here, the Pydantic model defines the expected structure, and the API uses it to generate a structured response.

The selected model must support Structured Outputs. The exact API syntax and supported schema features depend on the SDK and API being used.

## Validation Errors and Handling invalid data

Pydantic checks whether the provided data matches the defined model. If the data does not satisfy the expected types or constraints, Pydantic raises a `ValidationError`.

### Example

```python
from pydantic import BaseModel, ValidationError
class User(BaseModel):
    name: str
    age: int
try:
    user = User(name="Taylor", age="twenty")
    print(user)
except ValidationError as e:
    print(e)
```

Here, `age` is expected to be an integer, but the provided value is `"twenty"`, which cannot be converted into an integer. Therefore, Pydantic raises a `ValidationError`.

### What to do when a validation fails?

- **Check the Error:** Read the error message to identify the field causing the problem.
- **Correct the Data:** Fix the incorrect value or field type.
- **Validate Again:** Run the corrected data through the model.
- **Handle Errors:** Use `try-except` with `ValidationError` to prevent the application from crashing.
- **Retry When Appropriate:** If the invalid data came from an LLM, the application can request a corrected response or retry with clearer instructions.

## Limitations of structured outputs

Structured Outputs help enforce the response format, but they do not guarantee that every response is correct or complete. There are three important cases to handle:

### Business Rules

A schema checks the structure and data types, but it does not automatically verify every application-specific rule.

Example:

```python
class Product(BaseModel):
    name: str
    price: float
```

The schema accepts a product with a negative price because `-100` is still a valid float. However, a real application may require the price to be greater than zero. This requires additional validation using business rules or custom validators.

### Refusals

An LLM may refuse to answer a request due to safety restrictions. In such cases, the response may not follow the requested schema. The application must check whether the model returned a refusal and handle it separately instead of assuming that every response contains valid structured data.

### Incomplete Responses

A response may be incomplete if the model reaches its output token limit or the request is interrupted. For example, the model may generate only part of the expected JSON structure. The application should check the response status, identify the reason for incompleteness, and handle it appropriately. It should not treat an incomplete response as a successful result.

---

*Notes | Day 39*