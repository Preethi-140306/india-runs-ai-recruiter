import os
import csv

from pipeline.shortlist import CandidateShortlist

JOB_DESCRIPTION_FILE = "config/job_description.txt"
OUTPUT_FILE = "submission/submission.csv"
TOP_K = 100


def load_job_description():

    with open(
        JOB_DESCRIPTION_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return f.read()


def main():

    print("=" * 60)
    print("Generating Submission")
    print("=" * 60)

    job_description = load_job_description()

    pipeline = CandidateShortlist()

    results = pipeline.shortlist(
        job_description,
        retrieve_k=500,
        top_n=TOP_K
    )

    os.makedirs("submission", exist_ok=True)

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow([
            "candidate_id",
            "rank",
            "score",
            "reasoning"
        ])

        for rank, result in enumerate(results, start=1):

            candidate = result["candidate"]

            writer.writerow([
                candidate.candidate_id,
                rank,
                round(result["scores"]["final"], 4),
                result["reason"]
            ])

    print()
    print(f"Top {TOP_K} Candidates Generated")
    print(f"Submission Saved : {OUTPUT_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()