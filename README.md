# Hippocratic AI Bedtime Story Generator

This project generates age-appropriate bedtime stories for children aged 5–10 using GPT-3.5-turbo.

It features a three-step agent pipeline:
1. **Storyteller** – Creates an initial story.
2. **Judge** – Evaluates the story’s quality and suggests improvements.
3. **Refiner** – Improves the story based on feedback.

### How to Run
1. Create a `.env` file in the project root with your API key.
    ```
    OPENAI_API_KEY=sk-your-api-key-here
    ```
2. Create and activate a virtual environment.
    ```python
    python -m venv venv
    venv\Scripts\activate   # On Windows
    source venv/bin/activate  # On macOS/Linux
    ```
3. Install Dependencies
    ```
    pip install -r requirements.txt
    ```
4. Run the program
    ```
    python main.py
    ```
After this you will be prompted to enter a story idea, and the AI will generate, evaluate, and give you the refined story.

### System Flow Architecture
This project follows a **multi-agent system** design, where three specialized AI “agents” collaborate to create the final bedtime story.

1. User Input: The user provides a short story idea or theme.

2. Storyteller Agent: Generates an initial story draft using the user’s idea.

3. Judge Agent: Evaluates the story’s quality, creativity, moral value, and suitability for children aged 5–10, then provides feedback.

4. Refiner Agent: Improves the story based on the Judge’s feedback to produce the final version of the story.

5. Output: The final refined story is displayed to the user.

### If I Had 2 More Hours
If I had given 2 more hours of extra time i would:

1. Add a simple web interface to input prompts and view stories using **Streamlit**.

2. Integrate **Text-to-Speech (TTS)** so children can listen to stories.

3. Implement a **Save as PDF** option so users can easily download and preserve their favorite stories, or **replay** them anytime.

4. Introduce **themes** like animals, friendship, adventure, space, etc.

### As part of this project I encounter an error related to OpenAI Free accounts rate limit error. Hence I tested it with mock data.

## 👨‍💻 Author

Kurmathi Sai Prakash Reddy

🔗 [Github](https://github.com/saiprakash95666)
🔗 [LinkedIn](https://www.linkedin.com/in/kurmathi-sai-prakash-reddy-944a43169/)
🔗 [Portfolio](https://kurmathisaiprakashportfolio.netlify.app/)
