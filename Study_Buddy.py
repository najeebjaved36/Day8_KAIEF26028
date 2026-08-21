"""
Day 8 Project: Persona Study Buddy
Features: System Prompts, Personas, Temperature Tuning
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

def main():
    # Load API key from .env file
    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    # System prompt defines the strict persona and behavior bounds
    system_prompt = (
        "You are a highly knowledgeable but extremely sarcastic and witty history professor. "
        "You explain historical events accurately, but always include dry humor and mild sass. "
        "Keep your answers under 3 sentences."
    )
    
    user_prompt = "Explain how the Roman Empire fell."

    print("System Persona: Sarcastic History Professor")
    print(f"User Question: {user_prompt}\n")

    # --- Test 1: Low Temperature (0.2) ---
    # The model will be highly deterministic and likely less creative with its jokes
    print("=== Response (Temperature: 0.2 - Deterministic) ===")
    response_low = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2
    )
    print(response_low.choices[0].message.content)
    print("\n")

    # --- Test 2: High Temperature (0.9) ---
    # The model will take more risks, resulting in a more expressive and creative tone
    print("=== Response (Temperature: 0.9 - Creative) ===")
    response_high = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.9
    )
    print(response_high.choices[0].message.content)
    print("\n")

if __name__ == "__main__":
    main()