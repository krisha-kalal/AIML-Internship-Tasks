from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage,ToolMessage

@tool
def multiply(a:int,b:int)->int:
    """Multiply two numbers and give a result"""
    return f"{a}*{b}={a*b}"

@tool
def getweather(location:str)->str:
    """Get the weather at a location"""
    return f"It's sunny in {location}"

model = ChatOllama(model="llama3.2")
model_with_tools = model.bind_tools([getweather,multiply])

message = [HumanMessage(content="What is 3*12?")]
response = model_with_tools.invoke(message)

for i in response.tool_calls:
    print(f"Tool:{i['name']}")
    print(f"Args:{i['args']}")
    for j in getweather,multiply:
        if(j.name==i["name"]):
            result = j.invoke(i["args"])
            message.append(response)
            message.append(ToolMessage(content=result,tool_call_id=i["id"]))

ans = model_with_tools.invoke(message)
print("Answer:", ans.content)