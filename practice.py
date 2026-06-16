import json
import os
import requests
import dotenv
from google import genai
from google.genai import types

content = input("What you want too know: ")

dotenv.load_dotenv()

# API_KEY = os.getenv("API_KEY")

# print(API_KEY)

client = genai.Client()

config = types.GenerateContentConfig(
    system_instruction = "You are a helpful and concise AI helper.",
    temperature = 0.7
)

print("Sending request to AI")

try:
    response = client.models.generate_content(
        model = "gemini-3.5-flash",
        contents = content,
        config = config
    )

    print("\n --- ANSWER --- \n")

    print(response.text)

except Exception as e:
    print(e)


# class Student:

#     def __init__(self, name, math, science, english) :
#         self.name = name
#         self.math = math
#         self.science = science
#         self.english = english

#     def avg(self):
#         return (self.math + self.science + self.english)/3

# class Account:

    # amount = 0

    # def __init__(self, amount):
    #     self.amount = amount
    #     print(amount)

    # def debit(self, debit):
    #     self.amount = self.amount - debit

    # def credit(self, credit):
    #     self.amount = self.amount + credit

    # # @staticmethod
    # def balance(self):
    #     print(self.amount)

# s1 = Student("Ali", 98, 77, 89)

# ma = s1.avg()

# print(s1.name, "has scored", ma)

# c1 = Account(11)
# c1.credit(8)
# c1.debit(6)
# c1.balance()

# memory = [{"name": "ai", "msg":"HI"},{"name": "user", "msg":"Hello"}]

# with open("AI Ready Python/agent history.json", "r") as file:
#     x = file.read()

# data = json.loads(x)

# for item in memory:
#     data.append(item)

# with open("AI Ready Python/agent history.json", "w") as file:
#     json.dump(data,file,indent=4) 
