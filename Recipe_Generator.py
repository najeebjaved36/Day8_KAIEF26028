"""
Day 8 Project: Recipe & Shopping List Generator
Features: OpenAI API, Multi-turn Prompting, Information Extraction
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

def main():
    # Load API key from .env file
    load_dotenv()
    
    # Initialize the OpenAI client
    # Note: Requires OPENAI_API_KEY in the environment
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    available_ingredients = "chicken breast, rice, onions, garlic"
    
    # --- Turn 1: Generate the Recipe ---
    print(f"Available Ingredients: {available_ingredients}\n")
    print("Generating recipe...\n")
    
    # Message history array (stores the conversation)
    messages = [
        {"role": "system", "content": "You are a world-class chef. Provide short, practical recipes."},
        {"role": "user", "content": f"I only have: {available_ingredients}. Give me a simple recipe name and instructions. I might need a few extra basic ingredients."}
    ]

    response_1 = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages,
        temperature=0.7  # Slight creativity for the recipe
    )
    
    recipe_text = response_1.choices[0].message.content
    print("=== RECIPE ===")
    print(recipe_text)

    # --- Turn 2: Extract Shopping List ---
    # Append the AI's response to the history so it remembers the recipe
    messages.append({"role": "assistant", "content": recipe_text})
    # Add the follow-up prompt
    messages.append({
        "role": "user", 
        "content": "Based on the recipe you just gave me, and the ingredients I already have, generate a bulleted shopping list of ONLY the missing items I need to buy. Output nothing but the list."
    })

    print("\nExtracting missing items for shopping list...\n")
    response_2 = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages,
        temperature=0.0  # Temperature 0.0 for strict, deterministic extraction
    )

    shopping_list = response_2.choices[0].message.content
    print("=== SHOPPING LIST ===")
    print(shopping_list)

if __name__ == "__main__":
    main()