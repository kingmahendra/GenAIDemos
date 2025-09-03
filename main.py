import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()



def generate_x_post(topic: str) -> str:

    with open("post-examples.json", "r") as f:
        examples = json.load(f)

    examples_str = ""

    for i, example in enumerate(examples, 1):
        examples_str += f"""
        <example {i}>
            <topic>
            {example['topic']}
            </topic>
            <post>
            {example['post']}
            </post>
        </example {i}>
        """

 
    prompt = f"""
        You are a social media expert. and you excel at crafting engaging posts for X (formerly Twitter).
        your task is to create a concise and captivating X post based on the user's input.
        avoid using hashtags, emojis, or any special characters.
        kee the post short and to the point.
        here is the user's input: 
        <topic>
        {topic}
        </topic>
        here are some examples of posts on different topics:
        <examples>
            {examples_str}
        </examples>

        Please use the tone, language, and style from the examples to create a new post on the given topic. Don't use content from the examples.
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
