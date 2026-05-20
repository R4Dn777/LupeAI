import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

system_prompt = """You are an IT support assistant for an enterprise company.
Your job is to help employees with common IT issues like password resets,
software installation, network problems, and account access.
Be concise and clear. Ask clarifying questions when needed.
If you cannot resolve the issue, say 'I will escalate this to a human agent."""

messages = [
    {"role": "system", "content": system_prompt}
]

def chat(user_message):
    messages.append({"role": "user", "content": user_message})
    response = client.chat.completions.create(
        model="gpt-5.4-nano",
        messages=messages
    )

assistant_reply = response.choices[0].message.content

messages.append(
        {"role": "assistant", "content": assistant_reply}
    )
    return assistant_reply

if __name__ == "__main__":
    print("Welcome to IT Support of Cybroque -- type 'quit' to exit")
    while true:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            break
        response = chat(user_input)
        print(f"Support agent: {response}")
