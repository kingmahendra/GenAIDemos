
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()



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
    response = client.responses.create(**payload)
    return response.output_text


def main():
    # user input => AI (LLM)  to generate X post => output post
    user_input = input("What should be the post about: ")
    x_post = generate_x_post(user_input)
    print("Generated x post")
    print(x_post)


if __name__ == "__main__":
    main()
