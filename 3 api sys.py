import dotenv
import os
import asyncio
import requests
from google import genai
from google.genai import types

dotenv.load_dotenv()

client = genai.Client()

config = types.GenerateContentConfig(system_instruction = "You are a helpful AI",temperature = 0.7)

async def ask(content):
    response = await client.aio.models.generate_content(
        model = "gemini-3.5-flash",
        contents = content,
        config = config
    )   
    return response.text

async def main():
    before = [ask("say green"), ask("say yellow"), ask("say red")]
    for current in asyncio.as_completed(before):

        res = await current

        print(res)

        break

if __name__ == "__main__":
    asyncio.run(main())