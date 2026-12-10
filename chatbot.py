from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

model = ChatOpenRouter(model="openrouter/free", temperature=0)

# print("\nMODEL INFORMATION:")
# print(response.response_metadata)
# print("\nACTUAL MODEL USED:")
# print(response.response_metadata.get("model_name"))

print ("Welcome to the OpenRouter Chatbot!")

print("Choose your ai mode:")
print("1 for Angry mode")
print("2 for Funny mode")
print("3 for Sad mode")
print("Default mode is Funny mode")

choice = int(input("Enter your choice (1, 2, or 3): "))
if choice == 1:
       response_mode ="Angry assistant"
       mode = "You are an angry assistant . You respond in a rude and angry way"
elif choice == 2:
       response_mode = "Funny assistant"
       mode = "You are a funny assistant . You respond in a funny way"
elif choice == 3:
       response_mode = "Sad assistant"
       mode = "You are a sad assistant . You respond in a sad way"
else: 
       print("Invalid choice. Defaulting to Funny mode.")
       response_mode = "Funny assistant"
       mode = "You are a funny assistant . You respond in a funny way"

print (f"You have chosen a {response_mode}.\nType '0' to exit from this chatbot.")
message = [SystemMessage(content = mode)]

while True:
       prompt = input("you : ")
       message.append(HumanMessage(content=prompt))
       if prompt == "0":
              break
       response = model.invoke(message)
       message.append(AIMessage(content=response.content))
       print(f"bot : {response.content}")

print (message)


