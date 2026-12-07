import sys
import os
import json
import subprocess

# Import the necessary functions
from query_embedding import text_to_embedding, solr_knn_query  # This is in the current folder

if __name__ == "__main__":
    # Define constants
    base_dir = os.path.abspath("../../../Milestone2/project")
    queries_file = os.path.join(base_dir, "queries/queries.txt")
    trec_results_dir = os.path.join(base_dir, "trec_results")
    endpoint = "http://localhost:8983/solr"
    collection = "movies"

    # Read queries from file
    try:
        with open(queries_file, "r") as file:
            queries = file.readlines()
    except FileNotFoundError:
        print(f"Error: File {queries_file} not found.")
        sys.exit(1)

    # Process each query
    for query_num, query_text in enumerate(queries, start=1):
        query_text = query_text.strip()
        print(f"Processing query {query_num}: {query_text}")

        try:
            # Generate embedding for the query
            embedding = text_to_embedding(query_text)

            # Fetch results from Solr
            results = solr_knn_query(endpoint, collection, embedding, query_text)

            # Set the TREC results output file path
            output_file = os.path.join(trec_results_dir, f"results_q{query_num}semantic_trec.txt")

            # Pass the results to solr2trec.py via subprocess
            process = subprocess.Popen(
                ['python', os.path.abspath("../../../Milestone2/project/scripts/solr2trec.py"), '--output-file', output_file], 
                stdin=subprocess.PIPE, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE
            )

            # Send Solr results to solr2trec.py script
            solr_response_json = json.dumps(results, indent=2)
            stdout, stderr = process.communicate(input=solr_response_json.encode('utf-8'))

            if stderr:
                print(f"Error in solr2trec.py: {stderr.decode('utf-8')}")

        except Exception as e:
            print(f"Error processing query {query_num}: {e}")

    print(f"Processing complete. Results saved in {trec_results_dir}.")
