from datetime import datetime
from anthropic import Anthropic
from anthropic.types import ToolParam
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()
model = "claude-sonnet-4-5"


def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    if not date_format:
        raise ValueError('value format cannot be empty')
    return datetime.now().strftime(date_format)


get_current_datetime_schema = ToolParam(
    name="get_current_datetime",
    description="Returns the current date and time formatted as a string. Use this when you need to know the current date, time, or both.",
    input_schema={
        "type": "object",
        "properties": {
            "date_format": {
                "type": "string",
                "description": "A strftime-compatible format string that controls how the datetime is formatted.",
                "default": "%Y-%m-%d %H:%M:%S"
            }
        },
        "required": []
    }
)

message = []
message.append({
    "role": "user",
    "content": "what is the current date and time? format it as 'YYYY-MM-DD HH:MM:SS'"
})

response = client.messages.create(
    model=model,
    max_tokens=100,
    messages=message,
    tools=[get_current_datetime_schema]
)

message.append({
    "role": "assistant",
    "content": response.content
})

s=get_current_datetime(**response.content[0].input) 
print(s)