# Chat Models: invoke, stream, batch, Swapping Providers

## Chat models

Chat models are language models that use a sequence of messages as inputs and return messages as outputs (as opposed to traditional, plaintext LLMs).

## Initialize a model

The easiest way to get started with a standalone model in LangChain is to use `init_chat_model` to initialize one from a chat model provider of your choice like Groq or Ollama.

Two main use cases:
1. **Fixed model:** specify the model upfront and get a ready-to-use chat model.
2. **Configurable model:** choose to specify parameters (including model name) at runtime via config. Makes it easy to switch between models/providers without changing your code

Syntax:
```python
init_chat_model(
  model: str | None = None,
  *,
  model_provider: str | None = None,
  configurable_fields: Literal['any'] | list[str] | tuple[str, ...] | None = None,
  config_prefix: str | None = None,
  kwargs: Any = {}
) -> BaseChatModel | _ConfigurableModel
```

### Parameters of init_chat_model

- **model:** Name of the model to use, such as `llama-3.2`.
- **model_provider:** Provider of the model, such as `groq`, `ollama`, or `openai`.
- **configurable_fields:** Specifies which model parameters can be changed at runtime. Use `"any"` to make all supported fields configurable, or provide a list of specific fields.
- **config_prefix:** Adds a prefix to configuration keys. Useful when working with multiple configurable models.
- **kwargs:** Additional common model-specific parameters. These include:
1. temperature: Model temperature for controlling randomness.
2. max_tokens: Maximum number of output tokens.
3. timeout: Maximum time (in seconds) to wait for a response.
4. max_retries: Maximum number of retry attempts for failed requests.
5. base_url: Custom API endpoint URL.
6. rate_limiter: A BaseRateLimiter instance to control request rate.

## Invoke

The most straightforward way to call a model is to use `invoke()` with a single message or a list of messages.

A list of messages can be provided to a chat model to represent conversation history. Each message has a role that models use to indicate who sent the message in the conversation.

## Stream

Most models can stream their output content while it is being generated. By displaying output progressively, streaming significantly improves user experience, particularly for longer responses.

Calling `stream()` returns an iterator that yields output chunks as they are produced. You can use a loop to process each chunk in real-time.

As opposed to invoke(), which returns a single AIMessage after the model has finished generating its full response, stream() returns multiple AIMessageChunk objects, each containing a portion of the output text. Importantly, each chunk in a stream is designed to be gathered into a full message via summation. 

The resulting message can be treated the same as a message that was generated with invoke() — for example, it can be aggregated into a message history and passed back to the model as conversational context.

## Batch

Batching a collection of independent requests to a model can significantly improve performance and reduce costs, as the processing can be done in parallel.

By default, `batch()` will only return the final output for the entire batch. If you want to receive the output for each individual input as it finishes generating, you can stream results with batch_as_completed().

### Client-side parallelism

`batch()` uses client-side parallelism. This means LangChain manages multiple model calls from the client side so that independent requests can be processed concurrently. It is different from a provider's batch API, where the provider itself offers a separate service for submitting and processing batch jobs.

For example:
- **LangChain `batch()`:** Sends multiple individual model calls concurrently.
- **Provider batch API:** Uses a provider-specific batch processing service, which may have its own submission process and execution rules.

### Controlling parallel requests

For a large number of inputs, the maximum number of concurrent requests can be controlled using `max_concurrency`. This limits the number of requests running concurrently to 2.

```python
responses = model.batch(
    questions,
    config={"max_concurrency": 2}
)
```

## Automatic retries and timeouts

Model requests can sometimes fail because of network issues, rate limits, or temporary server errors. LangChain supports automatic retries for many chat model integrations.

### Automatic retries

Retries allow LangChain to attempt a failed request again instead of immediately stopping execution.

Most integrations use **exponential backoff**, which gradually increases the waiting time between retry attempts. Some implementations also add jitter (small random delays) to avoid multiple requests retrying at exactly the same time.

Common retryable errors include:
- Network and connection errors.
- Rate limit errors (HTTP 429).
- Temporary server errors (HTTP 5xx).

Authentication errors (HTTP 401) and invalid requests (HTTP 404) are generally not retried because repeating the same request will not fix them.

### max_retries

`max_retries` specifies the maximum number of retry attempts for failed requests. Here, LangChain can retry a failed request up to 3 times, depending on the provider integration and the type of error.

```python
model = init_chat_model(
    "llama-3.3-70b-versatile",
    model_provider="groq",
    max_retries=3
)
```

### timeout

`timeout` specifies the maximum time, in seconds, to wait for a model response before the request times out. Here, the request timeout is set to 120 seconds.

```python
model = init_chat_model(
    "llama-3.3-70b-versatile",
    model_provider="groq",
    timeout=120
)
```

Note: The default retry count and supported parameters can vary between provider integrations. Increasing `max_retries` does not fix invalid API keys or incorrect requests.

## Swapping providers

One advantage of `init_chat_model` is that the model can be changed without rewriting the rest of the application logic. The model initialization changes, but methods such as `invoke()`, `stream()`, and `batch()` remain the same.

---

*Notes | Day 40*