from groq import Groq

# Create client
client = Groq(api_key="GROQ_API_KEY")

# Chain-of-Thought prompt
prompt = """
Solve the following problem step by step.

Question:
If a train travels 60 km in 1 hour, how far will it travel in 3.5 hours?

Think through the problem step-by-step and then give the final answer.
"""

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

# Print the model output
print(response.choices[0].message.content)