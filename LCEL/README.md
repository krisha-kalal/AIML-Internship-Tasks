# LCEL and the Runnable Interface

## LCEL

LCEL or LangChain Expression Language is used to connect AI building blocks like prompts, models, data retrievers and parsers by using a “pipe” symbol (|) so that information flows smoothly from one part to another. 

Instead of writing complicated code, we just stack these blocks in the order we need and LCEL makes sure each step passes its output to the next. It’s designed to help developers build AI apps quickly, keep their code clean and modular and take advantage of features like parallel processing and easy debugging.

It comprises of two things:
- **Runnable Interface:** At the heart of LCEL are Runnables, modular components encapsulating functions or operations that can be chained. Any two Runnables can be combined using the pipe | operator thanks to the overloaded __or__ method, forming data flows where the output of one component becomes the input of the next.
- **Declarative Chains:** By using pipe operators, LCEL constructs chains differently from traditional LangChain objects, enhancing readability and developer experience.

## Runnable Interface

A unit of work that can be invoked, batched, streamed, transformed and composed.

### Key Methods

**invoke/ainvoke:** Transforms a single input into an output.
**batch/abatch:** Efficiently transforms multiple inputs into outputs.
**stream/astream:** Streams output from a single input as it's produced.
**astream_log:** Streams output and selected intermediate results from an input.

#### Built-in optimizations

- Batch: By default, batch runs invoke() in parallel using a thread pool executor. Override to optimize batching.
- Async: Methods with 'a' prefix are asynchronous. By default, they execute the sync counterpart using asyncio's thread pool. Override for native async.

### Composition

Runnable objects can be composed together to create chains in a declarative way. Any chain constructed this way will automatically have sync, async, batch, and streaming support. The main composition primitives are RunnableSequence and RunnableParallel.

RunnableSequence invokes a series of runnables sequentially, with one Runnable's output serving as the next's input. Construct using the | operator or by passing a list of runnables to RunnableSequence.

RunnableParallel invokes runnables concurrently, providing the same input to each. Construct it using a dict literal within a sequence or by passing a dict to RunnableParallel.

### Runnable PassThrough

Runnable to passthrough inputs unchanged or with additional keys. This Runnable behaves almost like the identity function, except that it can be configured to add additional keys to the output, if the input is a dict.

#### Example

```python
from langchain_core.runnables import RunnablePassthrough
passthrough = RunnablePassthrough()
result = passthrough.invoke("Hello, World.")
print(result)
```

### Runnable Lambda

RunnableLambda converts a python callable into a Runnable. Wrapping a callable in a RunnableLambda makes the callable usable within either a sync or async context.

RunnableLambda can be composed as any other Runnable and provides seamless integration with LangChain tracing. RunnableLambda is best suited for code that does not need to support streaming. 

If a RunnableLambda returns an instance of Runnable, that instance is invoked (or streamed) during execution.

#### Example

```python
from langchain_core.runnables import RunnableLambda
def add_five(x):
    return x + 5
def multiply_by_two(x):
    return x * 2
add_five = RunnableLambda(add_five)
multiply_by_two = RunnableLambda(multiply_by_two)
chain = add_five | multiply_by_two
chain.invoke(3)
```

### Runnable Parallel

Runnable that runs a mapping of Runnables in parallel. Returns a mapping of their outputs.

RunnableParallel is one of the two main composition primitives, alongside RunnableSequence. It invokes Runnables concurrently, providing the same input to each.

A RunnableParallel can be instantiated directly or by using a dict literal within a sequence.

#### Example

```python
from langchain_core.runnables import RunnableParallel, RunnableLambda
def to_uppercase(x): return x.upper()
def word_count(x): return len(x.split())
uppercase = RunnableLambda(to_uppercase)
count_words = RunnableLambda(word_count)
parallel = RunnableParallel({
    "upper": uppercase,
    "count": count_words
})
result = parallel.invoke("LangChain makes AI development easier")
print(result)
```

## Chaining with prompt | model | parser

```python
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq  
prompt = ChatPromptTemplate.from_template("Explain AI in one simple sentence.")
model = ChatGroq(model="openai/gpt-oss-120b")
parser = StrOutputParser()
chain = prompt | model | parser
result = chain.invoke({"concept": "recursion"})
print(result)
```

---

*Notes | Day 43*