#!/usr/bin/env python3

import sys
import os


def qrels_to_trec(qrels: list) -> None:
    """
    Converts qrels (query relevance judgments) to TREC evaluation format.

    Arguments:
    - qrels: A list of qrel lines (document IDs) from standard input.
    """
    output = []
    for line in qrels:
        doc_id = line.strip()
        output.append(f"0 0 {doc_id} 1")
    return "\n".join(output)

def process_qrels_files():
    """
    Processes all qrels files in the given directory, converting them to TREC format
    and saving them to the output directory.
    """
    # Ensure the output directory exists
    os.makedirs("./trec_qrels", exist_ok=True)

    # Iterate over each qrels file in the qrels directory
    for qrels_filename in os.listdir("./qrels"):
        # Only process .txt files
        if qrels_filename.endswith(".txt"):
            qrels_file_path = os.path.join("./qrels", qrels_filename)

            # Read qrels file
            with open(qrels_file_path, 'r', encoding='utf-8') as f:
                qrels = f.readlines()

            # Convert qrels to TREC format
            trec_output = qrels_to_trec(qrels)

            # Generate the output filename for TREC format
            output_filename = f"{os.path.splitext(qrels_filename)[0]}_trec.txt"
            output_file_path = os.path.join("./trec_qrels", output_filename)

            # Write the TREC formatted output to a file
            with open(output_file_path, 'w', encoding='utf-8') as f:
                f.write(trec_output)

            print(f"Processed {qrels_filename} -> {output_filename}")

if __name__ == "__main__":
    """
    Read qrels from stdin and output them in TREC format.
    """
     # Process all qrels files and convert them to TREC format
    process_qrels_files()
