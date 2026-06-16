import json

class Agent():
    def __init__(self, name, memory):
        self.name = name
        self.memory =[]

    def response(self, msg):
        # self.memory.append(f"User: {msg}")
        dict1 = {"role": "User", "msg":f"{msg}"}

        if msg.lower() == "hi" or msg.lower() == "hello" or msg.lower() == "hey":
            ai_reply = "Hi! May I know your name?"
            # self.memory.append(f"AI: {ai_reply}")
            dict2 = {"role": "AI", "msg":f"{ai_reply}"}

            msg = input(ai_reply)
            # self.memory.append(f"User: {msg}")
            dict3 = {"role": "User", "msg":f"{msg}"}

            ai_reply = f"hey {msg}! I am {self.name}"
            print(ai_reply)
            # self.memory.append(f"AI: {ai_reply}")
            dict4 = {"role": "AI", "msg":f"{ai_reply}"}


            with open("AI Ready Python/agent history.json", "r") as file:
                x = file.read()

            data = json.loads(x)

            # for item in self.memory:
            data.append(dict1)
            data.append(dict2)
            data.append(dict3)
            data.append(dict4)

            with open("AI Ready Python/agent history.json", "w") as file:
                json.dump(data,file,indent=4)
        else:
            print("Please start conversation using hi")
            ai_reply = "Please start conversation using hi"
            # self.memory.append(f"AI: {ai_reply}")
            dict2 = {"role": "AI", "msg":f"{ai_reply}"}
            
            with open("AI Ready Python/agent history.json", "r") as file:
                x = file.read()

            data = json.loads(x)

            # for item in self.memory:
            data.append(dict1)
            data.append(dict2)

            with open("AI Ready Python/agent history.json", "w") as file:
                json.dump(data,file,indent=4)

                
a1 = Agent("Jarvis", "1")

while True:

    msg = ""
    msg = input("Enter hey to start the conversation(or type exit): ")
    if msg.lower() == "exit":
        break
    else:
        a1.response(msg)
        # print()

# print(a1.memory)