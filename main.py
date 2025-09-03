import json
from dotenv import load_dotenv
from openai import OpenAI
import requests

load_dotenv()

client = OpenAI()

def get_website_html(url: str) -> str:
    try:
        response = requests.get(url)
        response.raise_for_status() # Raise an error for bad responses
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching the website: {e}")
        return ""

def extract_core_website_content(html: str) -> str:
    prompt = f"""
        You are a web content extraction expert. Your task is to extract the main content from the provided HTML.
        Ignore navigation menus, ads, footers, and any non-essential elements. Focus on the core text and relevant information.
        Here is the HTML content:
        <html>
        {html}
        </html>
        Please provide the extracted main content in plain text format.
    """

    payload = {
        "model": "gpt-4o-mini",
        "input": prompt,
    }
    response = client.responses.create(**payload)
    return response.output_text

def summarize_content(content: str) -> str:
    prompt = f"""
        You are a summarization expert. Your task is to create a concise summary of the provided content.
        Focus on the key points and main ideas, avoiding unnecessary details. The summary should be clear and easy to understand.
        Here is the content to summarize:
        <content>
        {content}
        </content>
        Please provide a brief summary in plain text format. Prefer bullet points and keep it under 100 words.
    """

    payload = {
        "model": "gpt-4o-mini",
        "input": prompt,
    }
    response = client.responses.create(**payload)
    return response.output_text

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
    website_url = input("Enter the website URL: ")
    print("Fetching HTML content from the website...")

    try:
        html_content = get_website_html(website_url)
    except Exception as e:
        print(f"Error fetching website content: {e}")
        return
    
    if not html_content:
        print("No HTML content found. Exiting.")
        return

    print("--------------------------------------")
    print("Extracting core content from the HTML...")
    core_content = extract_core_website_content(html_content)
    print("Core content extracted:")
    print(core_content)
    print("--------------------------------------")

    print("Summarizing the core content...")
    summary = summarize_content(core_content)
    print("Summary:")
    print(summary)
    print("--------------------------------------")

    print("Generating x post from the summary.")
    x_post = generate_x_post(summary)
    print("Generated x post")
    print(x_post)


if __name__ == "__main__":
    main()
