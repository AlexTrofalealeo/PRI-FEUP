import os
import subprocess

if __name__ == "__main__":
    # Set the base directory where you want to execute the commands
    base_dir = os.path.abspath("../../../Milestone2/project")

    evaluation_script = os.path.join(base_dir, "evaluation.sh")

    try:
        # Change the current working directory
        print(f"Changed working directory to: {base_dir}")

        # Execute the commands in the new working directory
        print("Running evaluation scripts...")

        # Run evaluation.py
        subprocess.run(["python", "evaluation.py"], check=True)

        os.chdir(base_dir)

        """ # Run qrels2trec.py
        subprocess.run(["python", "./scripts/qrels2trec.py"], check=True)

        # Run trec_eval.py with --query_count
        subprocess.run(["python", "./scripts/trec_eval.py", "--query_count", "5"], check=True)

        # Run plot_pr.py with --query_count
        subprocess.run(["python", "./scripts/plot_pr.py", "--query_count", "5"], check=True) """

        print(f"Running {evaluation_script}...")
        subprocess.run(["sh", evaluation_script], check=True)
        print("evaluation.sh executed successfully.")

        print("All commands executed successfully.")

    except Exception as e:
        print(f"An error occurred: {e}")
