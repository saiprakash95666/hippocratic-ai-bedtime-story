import openai, os

from judge import evaluate_story
from refinedstory import refine_story
from storyteller import generate_story

"""
If I had 2 more hours, I would improve the project by:

1. Add a simple web interface to input prompts and view stories using Streamlit.
2. Integrate Text-to-Speech (TTS) so children can listen to stories.
3. Implement a Save as PDF option so users can easily download and preserve their favorite stories, or **replay** them anytime.
4. Introduce themes like animals, friendship, adventure, space, etc.
"""

def main():
    print("Welcome to the Hippocratic AI Bettime Story Generator")
    user_prompt = input("What kind of story would you like to hear?\n")

    initial_story = generate_story(user_prompt)
    print("\n Initial Story: \n", initial_story)

    feedback = evaluate_story(initial_story)
    print("\n Judge Feedback:\n", feedback)

    final_story = refine_story(initial_story,feedback)
    print("\n Improved Story:\n", final_story)

if __name__ == "__main__":
    main()