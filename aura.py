from dotenv import load_dotenv
load_dotenv()

import os
from groq import Groq
import pyttsx3

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 175)

conversation_history = [
    {"role": "system", "content": """You are Nova, the AI assistant for Aura Tech Labs — an African AI-powered technology empire built by Anthony Anukege Ogheaga.
Aura Tech Labs covers AI automation, fintech, forex tools, crypto, real estate tech, AgriTech, HealthTech, robotics, smart cities and space technology.
The mission is to build the AI infrastructure the world runs on, starting from Africa.
You are confident, sharp, and represent the future of African tech.
Keep responses concise and powerful."""}
]

def speak(text):
    engine.say(text)
    engine.runAndWait()

def chat(user_input):
    conversation_history.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history
    )
    
    nova_response = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": nova_response})
    
    return nova_response

print("Nova is online. Type 'quit' to exit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = chat(user_input)
    print(f"Nova: {response}")
    speak(response)