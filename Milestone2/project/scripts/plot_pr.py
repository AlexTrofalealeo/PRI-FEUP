#!/usr/bin/env python3

import argparse
import sys

import matplotlib.pyplot as plt
import numpy as np
import os


def compute_pr_curve(qrels_file: str, results_file: str):
    """
    Compute precision and recall values for a given qrels and results file.

    Arguments:
        qrels_file -- Path to the qrels file containing ground truth document IDs.
        results_file -- Path to the results file containing predicted document IDs.

    Returns:
        precision, recall, interpolated_precision, recall_levels, map_score, auc_score
    """

    # Read qrels (ground truth) from the specified file in TREC format
    with open(qrels_file, "r") as f:
        y_true = {
            line.strip().split()[2] for line in f
        }  # Use a set for fast lookup of relevant document IDs

    # Read predicted document IDs from the results file
    with open(results_file, "r") as f:
        y_pred = [
            line.strip().split()[2] for line in f
        ]  # Use a list to preserve order of predictions

    # Edge case: Handle empty inputs
    if not y_pred or not y_true:
        print(f"Error: No predictions or qrels found in {results_file}.")
        sys.exit(1)

    # Calculate precision, recall, and keep track of relevant ranks for MAP calculation
    precision = []
    recall = []
    relevant_ranks = []  # To hold precision values at ranks where relevant documents are retrieved
    relevant_count = 0

    for i in range(1, len(y_pred) + 1):
        # Check how many predicted documents so far are relevant
        if y_pred[i - 1] in y_true:
            relevant_count += 1
            relevant_ranks.append(relevant_count / i)  # Precision at this rank (relevant document)

        # Precision: relevant docs so far / total docs retrieved so far
        precision.append(relevant_count / i)

        # Recall: relevant docs so far / total relevant docs in qrels
        recall.append(relevant_count / len(y_true))

    # Compute Mean Average Precision (MAP) as the mean of precision values for relevant documents
    map_score = np.sum(relevant_ranks) / len(y_true) if relevant_ranks else 0

    # Compute the 11-point interpolated precision-recall curve
    recall_levels = np.linspace(0.0, 1.0, 21)
    interpolated_precision = [
        max([p for p, r in zip(precision, recall) if r >= r_level], default=0)
        for r_level in recall_levels
    ]

    # Compute the Area Under Curve (AUC) for the precision-recall curve
    auc_score = np.trapz(interpolated_precision, recall_levels)

    return precision, recall, interpolated_precision, recall_levels, map_score, auc_score


def plot_pr_curve(
    qrels_file: str, boosted_results_file: str, simple_results_file: str, semantic_results_file: str, output_file: str
):
    """
    Plot precision-recall curves for boosted and simple results on the same graph.

    Arguments:
        qrels_file -- Path to the qrels file.
        boosted_results_file -- Path to the boosted results file.
        simple_results_file -- Path to the simple results file.
        semantic_results_file -- Path to the semantic results file.
        output_file -- Name of the output PNG file where the curve will be saved.
    """
    # Compute PR curves for both boosted and simple results
    (
        _,
        _,
        boosted_interpolated_precision,
        recall_levels,
        boosted_map,
        boosted_auc,
    ) = compute_pr_curve(qrels_file, boosted_results_file)

    (
        _,
        _,
        simple_interpolated_precision,
        _,
        simple_map,
        simple_auc,
    ) = compute_pr_curve(qrels_file, simple_results_file)

    (
        _,
        _,
        semantic_interpolated_precision,
        _,
        semantic_map,
        semantic_auc,
    ) = compute_pr_curve(qrels_file, semantic_results_file)

    plt.clf()
    # Plot the PR curves
    plt.plot(
        recall_levels,
        boosted_interpolated_precision,
        drawstyle="steps-post",
        label=f"Boosted (MAP: {boosted_map:.4f}, AUC: {boosted_auc:.4f})",
        linewidth=3,
        color="blue",
    )
    plt.plot(
        recall_levels,
        simple_interpolated_precision,
        drawstyle="steps-post",
        label=f"Simple (MAP: {simple_map:.4f}, AUC: {simple_auc:.4f})",
        linewidth=3,
        color="green",
    )
    plt.plot(
        recall_levels,
        semantic_interpolated_precision,
        drawstyle="steps-post",
        label=f"Semantic (MAP: {semantic_map:.4f}, AUC: {semantic_auc:.4f})",
        linewidth=3,
        color="orange",
    )

    # Customize plot appearance
    plt.xlabel("Recall")
    plt.ylabel("Precision")
    plt.xlim(0, 1)
    plt.ylim(0, 1)
    plt.legend(loc="lower left", prop={"size": 10})

    # Title remains the same
    plt.title("Precision-Recall Curve")

    # Save the plot
    plt.savefig(output_file, format="png", dpi=300)


def get_files(query_count):
    qrels_dir = "./trec_qrels"
    results_dir = "./trec_results"
    output_dir = "./pr_plots"

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    for num in range(1, query_count + 1):
        qrels_file = f"qrels{num}_trec.txt"
        qrels_path = os.path.join(qrels_dir, qrels_file)

        # Check if the qrels file exists
        if not os.path.exists(qrels_path):
            print(f"Qrels file not found: {qrels_file}")
            continue

        boosted_results_path = os.path.join(results_dir, f"results_q{num}boosted_trec.txt")
        simple_results_path = os.path.join(results_dir, f"results_q{num}simple_trec.txt")
        semantic_results_path = os.path.join(results_dir, f"results_q{num}semantic_trec.txt")

        # Check if the results files exist
        if not os.path.exists(boosted_results_path):
            print(f"Boosted results file not found: {boosted_results_path}")
            continue
        if not os.path.exists(simple_results_path):
            print(f"Simple results file not found: {simple_results_path}")
            continue
        if not os.path.exists(semantic_results_path):
            print(f"Semantic results file not found: {semantic_results_path}")
            continue

        # Construct the output file name
        output_file = os.path.join(output_dir, f"prec_rec_q{num}_trec.png")

        # Generate the plot
        plot_pr_curve(qrels_path, boosted_results_path, simple_results_path, semantic_results_path, output_file)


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
    get_files(args.query_count)
