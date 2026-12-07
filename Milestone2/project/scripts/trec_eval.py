import subprocess
import argparse

def run_trec_eval(query_count):
    for query_index in range(1, query_count + 1):
        # Define the qrels and results filenames
        qrels_file = f"qrels{query_index}_trec.txt"
        
        # Run the trec_eval for both boosted and simple collections
        for collection_type in ['boosted', 'simple', 'semantic']:
            results_file = f"results_q{query_index}{collection_type}_trec.txt"
            
            # Construct the command
            command = f"wsl trec_eval ./trec_qrels/{qrels_file} ./trec_results/{results_file}"
            
            # Run the command using subprocess
            print(f"Running: {command}")
            try:
                subprocess.run(command, shell=True, check=True)
            except subprocess.CalledProcessError as e:
                print(f"Error running command: {e}")

if __name__ == "__main__":
    # Set up argument parsing for the number of queries
    parser = argparse.ArgumentParser(description="Run trec_eval for multiple queries.")
    parser.add_argument(
        "--query_count", 
        type=int, 
        help="Number of queries to process."
    )

    # Parse the command-line arguments
    args = parser.parse_args()

    # Run trec_eval for the given number of queries
    run_trec_eval(args.query_count)