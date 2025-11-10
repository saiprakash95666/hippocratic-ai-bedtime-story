import os, openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def refine_story(story: str, feedback: str) -> str:
    """This model refines story based on judge feedback."""
    refinement_prompt = (
        "You are a story editor improving a bedtime story for children aged between 5 to 10."
        "Revise the story based on the feedback while keeping its core idea intact by"
        "maintaining age-appropriateness, tone safety like no fear or violence for child safety."
    )

    response = openai.ChatCompletion.create(
        model = "gpt-3.5-turbo",
        messages = [
            {"role": "system", "content": refinement_prompt},
            {"role": "user", "content": f"Story:\n{story}\n\nFeedback:\n{feedback}"}
        ],
        temperature = 0.5,
        max_tokens = 3000
    )

    return response.choices[0].message["content"]