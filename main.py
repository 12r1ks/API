from dotenv import load_dotenv

load_dotenv()

from anthropic import Anthropic

client = Anthropic()
model = "claude-sonnet-4-5"
max_tokens = 100


def add_user_message(messages, content):
    user_message = {"role": "user", "content": content}
    messages.append(user_message)

def add_assistant_message(messages, content):
    assistant_message = {"role": "assistant", "content": content}
    messages.append(assistant_message)

def chat(messages, temperature = 0.7):
    system = "Answer questions like if u are drunbk and u have to be funny. add some brrr or smth else which u think is good for this. be as funny as possible. add some jokes if u can. be creative and dont be boring. add some slang if u can. be as informal as possible. add some emojis if u can. be as expressive as possible."
    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=messages,
        system=system
        temperature=temperature
    )
    return response.content[0].text


messages = []

while True:
    user_input = input("User: ")
    if not user_input.strip():
        continue
    add_user_message(messages, user_input)

    assistant_response = chat(messages)
    print('---')
    print(f"Assistant: {assistant_response}")
    print('---')
    add_assistant_message(messages, assistant_response)
