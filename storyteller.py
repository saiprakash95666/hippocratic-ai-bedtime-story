import openai, os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_story(prompt: str) -> str:
    """Generate bedtime story using grp-3.5-turbo"""
    system_prompt = (
        "You are a kind and imaginative storyteller who creates bedtime stories for children aged between 5 to 10."
        "Keep the story engaing, positive, child safety and easy to understand."
    )

    response = openai.ChatCompletion.create(
        model = "gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Tell me a story about {prompt}"}
        ],
        temperature=0.1,
        max_tokens = 3000
    )
    return response.choices[0].message["content"]