import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def generate_x_post(topic: str) -> str:
    prompt = f"""
        You are a social media expert. and you excel at crafting engaging posts for X (formerly Twitter).
        your task is to create a concise and captivating X post based on the user's input.
        avoid using hashtags, emojis, or any special characters.
        kee the post short and to the point.
        here is the user's input: 
        <topic>
        {topic}
        </topic>
    """
    payload = {
        "model": "gpt-4o-mini",
        "input": prompt,
    }
    response = requests.post(
        "https://api.openai.com/v1/responses", 
        json = payload,
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPENAI_API_KEY}",
        }
    )

    response_text = response.json().get("output", [{}])[0].get("content", [{}])[0].get("text", "")
    return response_text


def main():
    # user input => AI (LLM)  to generate X post => output post
    user_input = input("What should be the post about: ")
    x_post = generate_x_post(user_input)
    print("Generated x post")
    print(x_post)


if __name__ == "__main__":
    main()
