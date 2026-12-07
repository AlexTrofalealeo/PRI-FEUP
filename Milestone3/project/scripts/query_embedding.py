import requests
from sentence_transformers import SentenceTransformer
import json

def text_to_embedding(text):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embedding = model.encode(text, convert_to_tensor=False).tolist()
    
    # Convert the embedding to the expected format
    embedding_str = "[" + ",".join(map(str, embedding)) + "]"
    return embedding_str

""" def solr_knn_query(endpoint, collection, embedding, query_text):
    url = f"{endpoint}/{collection}/select"

    data = {
        #"q":f"{{!edismax qf='overview^2 movie_reviews.content^3 cast_people.name^4 movie_genres.name^10' mm=1 pf='overview^3 movie_reviews.content^4' ps=2 qs=3 tie=0.1}}Leonardo DiCaprio",
        "q":f"{{!knn f=vector topK=200 minReturn=0.68}}{embedding} {query_text}",
        "rq":"{!rerank reRankQuery=$bst reRankWeight=0.03}",
        "bst":"{!func v=sum(mul(scale(rotten_tomatoes_score,0,10),2),mul(imdb_score,2.5),mul(vote_average,2),mul(scale(popularity,0,10),1.5))}",
        "fl": "id,title,score, imdb_score",
        "rows": 10,
        "wt": "json",
        "defType": "edismax",
        "qf":"overview^0.02 movie_reviews.content^0.03 cast_people.name^0.04 movie_genres.name^0.1",
        "mm": "1",
        "pf":"overview^0.03 movie_reviews.content^0.04",
        "ps":"2",
        "qs":"3", 
        "tie":"0.1",
    }
    
    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }
    
    response = requests.post(url, data=data, headers=headers)
    response.raise_for_status()
    return response.json() """

def solr_knn_query(endpoint, collection, embedding, query_text):
    url = f"{endpoint}/{collection}/select"

    data_semantic = {
        "q": f"{{!knn f=vector topK=200 minReturn=0.68}}{embedding}",
        "rq": "{!rerank reRankQuery=$bst reRankWeight=0.03}",
        "bst": "{!func v=sum(mul(scale(rotten_tomatoes_score,0,10),2),mul(imdb_score,2.5),mul(vote_average,2),mul(scale(popularity,0,10),1.5))}",
        "fl": "id,title, overview, score,imdb_score, rotten_tomatoes_score, cast_people.name, movie_genres.name, release_date",
        "rows": 200,
        "wt": "json"
    }

    data_keyword = {
        "q": f"{query_text}",
        "fl": "id,title, overview, score,imdb_score, rotten_tomatoes_score, cast_people.name, movie_genres.name, release_date",
        "defType":"edismax",
        "q.op":"OR",
        "start": 0,
        "rows": 200,
        "indent": "true",
        "qf":"title overview movie_reviews.content cast_people.name^5 movie_genres.name^5",
        "mm": "1<50%",
        "pf":"overview movie_reviews.content cast_people.name^10",
        "ps":"2",
        "qs":"3", 
        "tie":"0.1",
        "bf":"scale(rotten_tomatoes_score,0,10)^2 imdb_score^2.5 vote_average^2 scale(popularity,0,10)^1.5 recip(ms(NOW,release_date),3.16e-11,1,1)"
    }

    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    response_semantic = requests.post(url, data=data_semantic, headers=headers)
    response_semantic.raise_for_status()
    semantic_results = response_semantic.json()

    response_keyword = requests.post(url, data=data_keyword, headers=headers)
    response_keyword.raise_for_status() 
    keyword_results = response_keyword.json()

    combined_results = combine_scores(semantic_results, keyword_results)
    return combined_results

def combine_scores(semantic_results, keyword_results, semantic_weight=0.6, keyword_weight=0.4):
    combined_results = []

    # Merge the results based on some criteria (e.g., movie ID or title)
    for keyword_item in keyword_results['response']['docs']:
        movie_id = keyword_item['id']
        score_keyword = keyword_item['score']
        
        # Find corresponding keyword result
        semantic_item = next((item for item in semantic_results['response']['docs'] if item['id'] == movie_id), None)
        
        if semantic_item:
            score_semantic = semantic_item['score']
        else:
            score_semantic = 0  # If not found, assume no keyword score

        # Combine scores (you can modify the weighting logic as needed)
        combined_score = (score_semantic * semantic_weight) + ((score_keyword * 0.055) * keyword_weight)
        
        # Add the movie to the final list with the combined score
        combined_results.append({
            "id": movie_id,
            "title": keyword_item['title'],
            "combined_score": combined_score,
            "imdb_score": keyword_item.get('imdb_score', 'N/A'), 
            "rotten_tomatoes_score": keyword_item.get('rotten_tomatoes_score', 'N/A'), 
            "overview": keyword_item.get('overview', 'N/A'), 
            "cast": keyword_item.get('cast_people.name', 'N/A'),
            "genres": keyword_item.get('movie_genres.name', 'N/A'),
            "release_date": keyword_item.get('release_date', 'N/A')
        })
    
    # Optionally sort by the combined score
    combined_results.sort(key=lambda x: x['combined_score'], reverse=True)

    # Format combined_results into the structure expected by display_results
    formatted_results = {
        "response": {
            "docs": [
                {
                    "id": result["id"],
                    "title": result["title"],
                    "score": result["combined_score"],
                    "imdb_score": result["imdb_score"], 
                    "rotten_tomatoes_score": result["rotten_tomatoes_score"], 
                    "overview": result["overview"],
                    "cast": result["cast"], 
                    "genres": result["genres"], 
                    "release_date": result["release_date"]
                }
                for result in combined_results[:20]
            ]
        }
    }

    return formatted_results

def display_results(results):
    docs = results.get("response", {}).get("docs", [])
    if not docs:
        print("No results found.")
        return

    for doc in docs:
        print(f"* {doc.get('id')} {doc.get('title')} [score: {doc.get('score'):.2f}] imdb: {doc.get('imdb_score'):.2f}")

def main():
    solr_endpoint = "http://localhost:8983/solr"
    collection = "movies"
    
    query_text = input("Enter your query: ")
    embedding = text_to_embedding(query_text)

    try:
        results = solr_knn_query(solr_endpoint, collection, embedding, query_text)
        display_results(results)
    except requests.HTTPError as e:
        print(f"Error {e.response.status_code}: {e.response.text}")

if __name__ == "__main__":
    main()
