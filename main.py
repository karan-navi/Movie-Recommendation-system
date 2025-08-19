import requests
import json

API_KEY = "AIzaSyBdPW_HZ7yWOIK9v8bFn8IDhvCRaxTrfNA"
MODEL_NAME = "gemini-2.5-flash-preview-05-20"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={API_KEY}"

# Mapping of genre IDs to names
GENRE_MAP = {
    28: "Action",
    12: "Adventure",
    35: "Comedy",
    18: "Drama",
    27: "Horror",
    10749: "Romance",
    878: "Science Fiction",
    53: "Thriller"
}


def get_llm_recommendations(prompt):
    """
    Sends a prompt to the Gemini API to get movie recommendations.
    Args:
        prompt (str): The text prompt to send to the LLM.
    Returns:
        str: The generated text response from the LLM, or an error message.
    """
    headers = {
        'Content-Type': 'application/json'
    }
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }
    
    try:
        response = requests.post(API_URL, headers=headers, data=json.dumps(payload))
        response.raise_for_status() # Raise an HTTPError for bad responses (4xx or 5xx)
        
        data = response.json()
        
        # Safely access the generated text from the JSON response
        if 'candidates' in data and data['candidates']:
            candidate = data['candidates'][0]
            if 'content' in candidate and 'parts' in candidate['content']:
                return candidate['content']['parts'][0]['text']
        return "Error: Could not retrieve a valid response from the API."

    except requests.exceptions.HTTPError as errh:
        return f"HTTP Error: {errh}"
    except requests.exceptions.ConnectionError as errc:
        return f"Error Connecting: {errc}"
    except requests.exceptions.Timeout as errt:
        return f"Timeout Error: {errt}"
    except requests.exceptions.RequestException as err:
        return f"An unexpected error occurred: {err}"
    except (json.JSONDecodeError, KeyError) as e:
        return f"Error parsing API response: {e}"

def display_recommendations(recommendations_text):
    """
    Prints the recommendations from the LLM in a user-friendly format.
    Args:
        recommendations_text (str): The text containing the recommendations.
    """
    print("\n==============================================")
    print("      LLM-Powered Movie Recommendations")
    print("==============================================")
    print(recommendations_text)
    print("\n==============================================")

def get_user_genre_preference():
    """
    Prompts the user to select a genre and returns the corresponding name.
    Returns:
        str or None: The genre name selected by the user, or None if the
                     input is invalid.
    """
    print("\nPlease select a genre for your recommendation:")
    genres = list(GENRE_MAP.values())
    for i, genre in enumerate(genres, 1):
        print(f"[{i}] {genre}")
    
    try:
        choice = int(input("\nEnter the number of your preferred genre: "))
        if 1 <= choice <= len(genres):
            return genres[choice - 1]
        else:
            print("Invalid choice. Please enter a number from the list.")
            return None
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None

# MAIN SCRIPT EXECUTION
def main():
    """
    The main function to run the LLM-powered movie recommendation application.
    """
    print("Starting LLM-Powered Movie Recommendation System...")

    user_genre = get_user_genre_preference()

    if user_genre:
        print(f"Requesting recommendations for {user_genre} movies...")
        prompt = (
            f"Please act as a movie critic. Recommend three popular {user_genre} "
            "movies. For each movie, provide the title, a brief summary, "
            "and explain why it is a classic example of the genre. "
            "Format the response in a clear, readable list."
        )
        
        recommendations = get_llm_recommendations(prompt)
        display_recommendations(recommendations)
    else:
        print("Exiting application.")

if __name__ == "__main__":
    main()