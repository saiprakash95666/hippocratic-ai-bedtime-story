import os, openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def evaluate_story(story: str) -> str:
    """Judge model evaluates the story quality and gives improvement feedback."""
    judge_prompt = (
        "You are a judge evaluating a children's bedtime story for ages 5-10."
        "Rate clarity, emotional tone, creativity and age-appropriateness."
        "Provide 2-3 specific suggestions for improvement."
    )

    response = openai.ChatCompletion.create(
        model = "get-3.5-turbo",
        messages = [
            {"role": "system", "content": judge_prompt},
            {"role": "user", "content": story}
        ],
        temperature = 0.3,
        max_tokens = 1500
    )

    return response.choices[0].message["content"]