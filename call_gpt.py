from openai import OpenAI
from keys import OPENAI_KEY
from datetime import datetime

client = OpenAI(api_key=OPENAI_KEY)

# Read power prompt
with open("power_prompt.txt", "r") as f:
    prompt = f.read()

# Add today's date
prompt = prompt.replace("TODAY", datetime.now().strftime("%Y-%m-%d"))

print("Calling GPT with POWER prompt...")
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": prompt}]
)

output = response.choices[0].message.content
print("Got intelligent response!")

# Auto-save to stocks.py
with open("stocks.py", "w") as f:
    f.write(output)
    
print("Saved to stocks.py")
print(output)
