#!/usr/bin/env python3

import argparse
import json
import sys
from pathlib import Path

import requests
import subprocess


def fetch_solr_results(query_file, query_params, solr_uri, boosted_collection, simple_collection):
    """
    Fetch search results from a Solr instance based on the query parameters.

    Arguments:
    - query_file: Path to the JSON file containing Solr query parameters.
    - solr_uri: URI of the Solr instance (e.g., http://localhost:8983/solr).
    - collection: Solr collection name from which results will be fetched.

    Output:
    - Prints the JSON search results to STDOUT.
    """
    # Load the query parameters from the JSON file
    try:
        query_params = json.load(open(query_params))
    except FileNotFoundError:
        print(f"Error: Query file {query_params} not found.")
        sys.exit(1)

    # Read queries from the query file, one per line
    try:
        with open(query_file, 'r') as f:
            queries = f.readlines()
    except FileNotFoundError:
        print(f"Error: Query file {query_file} not found.")
        sys.exit(1)


    # For each query in the query_file
    for query_index, line in enumerate(queries, start=1):
        # Clean up the query (strip any extra whitespace)
        query = line.strip()
        if query:  # Only process non-empty lines
            # Update the query parameter with the new query
            boosted_params = query_params["boosted"]
            boosted_params['query'] = query
            send_to_solr(solr_uri, boosted_params, boosted_collection, query_index)

            simple_params = query_params["simple"]
            simple_params['query'] = query
            send_to_solr(solr_uri, simple_params, simple_collection, query_index)


def send_to_solr(solr_uri, query_params, collection, query_index):
    """
    Sends the query parameters to Solr, retrieves the results, and passes them to solr2trec.py.
    
    Arguments:
    - solr_uri: URI of the Solr instance.
    - query_params: The parameters for the Solr query.
    - collection_type: The type of Solr collection (boosted or simple).
    """
    # Determine the Solr collection based on the collection_type
    uri = f"{solr_uri}/{collection}/select"

    # Send the POST request to Solr
    try:
        response = requests.post(uri, json=query_params)
        response.raise_for_status()  # Raise error if the request failed
    except requests.RequestException as e:
        print(f"Error querying Solr: {e}")
        sys.exit(1)

    # Fetch the Solr results in JSON format
    results = response.json()
    #print(json.dumps(results, indent=2))

    if collection == 'boosted':
        output_file = f"results_q{query_index}boosted_trec.txt"
    else:
        output_file = f"results_q{query_index}simple_trec.txt"

    # Pass the results to solr2trec.py via subprocess
    process = subprocess.Popen(
        ['python', './scripts/solr2trec.py', '--output-file', output_file], 
        stdin=subprocess.PIPE, 
        stdout=subprocess.PIPE, 
        stderr=subprocess.PIPE
    )

    # Send Solr results to solr2trec.py script
    solr_response_json = json.dumps(results, indent=2)
    stdout, stderr = process.communicate(input=solr_response_json.encode('utf-8'))

    if stderr:
        print(f"Error in solr2trec.py: {stderr.decode('utf-8')}")

if __name__ == "__main__":
    # Set up argument parsing for the command-line interface
    parser = argparse.ArgumentParser(
        description="Fetch search results from Solr and output them in JSON format."
    )

    # Add arguments for query file, params file, Solr URI, boosted collection name and simple collection name
    parser.add_argument(
        "--query",
        type=Path,
        required=True,
        help="Path to the JSON file containing the Solr query.",
    )
    parser.add_argument(
        "--params",
        type=Path,
        required=True,
        help="Path to the JSON file containing the Solr query parameters.",
    )
    parser.add_argument(
        "--uri",
        type=str,
        default="http://localhost:8983/solr",
        help="The URI of the Solr instance (default: http://localhost:8983/solr).",
    )
    parser.add_argument(
        "--boosted_collection",
        type=str,
        default="boosted",
        help="Name of the Solr boosted collection to query (default: 'boosted').",
    )
    parser.add_argument(
        "--simple_collection",
        type=str,
        default="simple",
        help="Name of the Solr simple collection to query (default: 'simple').",
    )

    # Parse command-line arguments
    args = parser.parse_args()

    # Call the function with parsed arguments
    fetch_solr_results(args.query, args.params, args.uri, args.boosted_collection, args.simple_collection)
