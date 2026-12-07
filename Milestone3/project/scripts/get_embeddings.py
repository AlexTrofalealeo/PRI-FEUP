import sys
import json
from sentence_transformers import SentenceTransformer

# Load the SentenceTransformer model
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_embedding(text):
    # The model.encode() method already returns a list of floats
    return model.encode(text, convert_to_tensor=False).tolist()

if __name__ == "__main__":
    
    if len(sys.argv) != 2:
        print("Usage: python script.py <input_file>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = "data/semantic_movies.json"

    with open(input_file, "r", encoding="utf-8") as infile:
        data = json.load(infile)

    # Update each document in the JSON data
    for document in data:
        # Extract fields if they exist, otherwise default to empty strings
        title = document.get("title", "")
        overview = document.get("overview", "")
        
        # Extract all review content from the "movie_reviews" array
        movie_reviews = " ".join(
            review.get("content", "") for review in document.get("movie_reviews", [])
        )
        
        # Extract cast names from the "cast_people" array
        cast_name = " ".join(
            cast.get("name", "") for cast in document.get("cast_people", [])
        )

        # Extract genre names from the "movie_genres" array
        movie_genres = " ".join(
            genre.get("name", "") for genre in document.get("movie_genres", [])
        )

        combined_text = title + " " + overview + " " + movie_reviews + " " + cast_name + " " + movie_genres           
        document["vector"] = get_embedding(combined_text)

    # Output updated JSON to STDOUT
    with open(output_file, "w", encoding="utf-8") as outfile:
        json.dump(data, outfile, indent=4, ensure_ascii=False)
    
    print(f"Output written to {output_file}")
