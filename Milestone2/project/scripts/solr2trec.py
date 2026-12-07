#!/usr/bin/env python3

import argparse
import json
import sys
import os


def solr_to_trec(solr_response, run_id="run0", output_file="trec_results.txt"):
    """
    Converts Solr search results to TREC format and writes the results to a specified file.

    Format:
    qid     iter    docno       rank    sim     run_id
    0       Q0      M.EIC028    1       0.80    run0

    Arguments:
    - solr_response: Dictionary containing Solr response with document IDs and scores.
    - run_id: Identifier for the experiment or system (default: run0).
    - output_file: Path to the output file where TREC results will be written (default: 'trec_results.txt').

    Output:
    - Writes the converted results to the specified output file in TREC format.
    """
    try:
        # Extract the document results from the Solr response
        docs = solr_response["response"]["docs"]

        # Ensure the /trec_results directory exists
        os.makedirs("trec_results", exist_ok=True)

        # Define the output file path within the /trec_results directory
        output_path = os.path.join("trec_results", output_file)

        # Open the output file in write mode
        with open(output_path, "w") as file:
            # Enumerate through the results and write them in TREC format
            for rank, doc in enumerate(docs, start=1):
                file.write(f"0 Q0 {doc['id']} {rank} {doc['score']} {run_id}\n")

        print(f"TREC results written to {output_path}")

    except KeyError:
        print("Error: Invalid Solr response format. 'docs' key not found.")
        sys.exit(1)



if __name__ == "__main__":
    # Set up argument parsing for command-line interface
    parser = argparse.ArgumentParser(description="Convert Solr results to TREC format.")

    # Add argument for optional run ID
    parser.add_argument(
        "--run-id",
        type=str,
        default="run0",
        help="Experiment or system identifier (default: run0).",
    )
    parser.add_argument(
        "--output-file",
        type=str,
        default="trec_results.txt",
        help="Output file (default: trec_results.txt).",
    )

    # Parse command-line arguments
    args = parser.parse_args()

    # Load Solr response from STDIN
    solr_response = json.load(sys.stdin)

    # Convert Solr results to TREC format and write to STDOUT
    solr_to_trec(solr_response, args.run_id, args.output_file)
