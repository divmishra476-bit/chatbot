from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

conversation = []

while True:
    user_input = input("You: ")
    
    if user_input == "quit":
        break
    
    conversation.append({"role": "user", "content": user_input})
    
    if len(conversation) > 10:
        conversation = conversation[-10:]
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation
    )
    
    ai_reply = response.choices[0].message.content
    
    conversation.append({"role": "assistant", "content": ai_reply})
    
    print("AI:", ai_reply)