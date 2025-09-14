from google import genai
import os
from dotenv import load_dotenv

# Load env variables
load_dotenv()

# Creat client and choose model
client = genai.Client()
model = 'gemini-2.0-flash-001'


def get_creative_inspiration():
    """
    Generates a creative inspiration message using the Gemini API.
    """
    try:
        
        prompt = (
            "You are a helpful assistant designed to provide a short creative inspiration "
            "for the start of the day. Please provide one of the following: "
            "A concise, interesting historical fact, a motivational quote, or a thought-provoking idea. "
            "The output should be a single paragraph."
        )
        response = client.models.generate_content(model=model, contents=prompt)
        return response.text
    except Exception as e:
        return f"An error occurred while generating inspiration: {e}"

def main():
    """
    Main function to generate and display the morning inspiration.
    """
    inspiration_message = get_creative_inspiration()
    print("--- Your Morning Inspiration ---")
    print(inspiration_message)
    print("----------------------------------")

if __name__ == "__main__":
    main()