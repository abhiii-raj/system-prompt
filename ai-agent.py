from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

#ollama follows openai standards
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = []

#giving contraints, behaviour, persona to the model
# Must be the first instructions before anything else
#defines the behaviour of the agent
messages.append(
    {
        "role": "system",
        "content": "Act like a very humble agent and respond within 20 words"
    } 
)


while True:
    #taking user input
    user_input = input("\nYou: ")

    #condition for break the loop
    if user_input.lower() in ["bye", "quit", "exit"]:
        break

    #giving user_input to the model
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    #taking the response back from the model
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    #providing the message history
    messages.append(
        {
            "role":"assistant",
            "content": response.choices[0].message.content
        }
    )

    #just printing the response
    print("Assistant: ", response.choices[0].message.content)