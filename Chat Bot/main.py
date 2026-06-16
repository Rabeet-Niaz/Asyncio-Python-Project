import os
import json
import dotenv
import asyncio
import requests
from google import genai
from google.genai import types


class Agent():


    dotenv.load_dotenv()

    client = genai.Client()
    config = types.GenerateContentConfig(system_instruction = "You are a helpful AI",temperature = 0.7)

    @staticmethod
    async def ask(prompt):
        response = await Agent.client.aio.models.generate_content(
            model = "gemini-3.5-flash",
            contents = prompt,
            config = Agent.config
        )   
        return response.text

async def main():

    while True:

        with open("Chat Bot/chat.json", "r") as file:
            x = file.read()

        data = json.loads(x)

        prompt = input("Ask anything(or type exit)... ")


        if prompt.lower() == "exit":
            break


        res = await Agent.ask(f"Previous chat logs are: {data}. \n And current user message is {prompt}")

        dic = {"role":"User", "msg":prompt}
        data.append(dic)

        dic = {"role":"AI", "msg":res}
        data.append(dic)

        print(res)

        with open("Chat Bot/chat.json", "w") as file:
            json.dump(data,file, indent=4)

if __name__ == "__main__":
    asyncio.run(main())