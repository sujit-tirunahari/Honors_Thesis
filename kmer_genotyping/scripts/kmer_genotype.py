import argparse
import pandas as pd


def call_genotype(hap1_ratio, hap2_ratio):
    if hap1_ratio >= 0.75 and hap2_ratio <= 0.25:
        return "hap1/hap1"
    elif hap1_ratio <= 0.25 and hap2_ratio >= 0.75:
        return "hap2/hap2"
    elif 0.25 < hap1_ratio < 0.75 and 0.25 < hap2_ratio < 0.75:
        return "hap1/hap2"
    else:
        return "Ambiguous"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--counts-dir", required=True)
    parser.add_argument("--samples", nargs="+", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    results = []

    for sample in args.samples:
        medians = []

        for group in ["hap1", "hap2", "shared"]:
            filename = f"{args.counts_dir}/{sample}_{group}_kmer_counts.tsv"

            df = pd.read_csv(filename, sep="\t", header=None)
            medians.append(df[1].median())

        hap1, hap2, shared = medians

        if pd.isna(shared) or shared == 0:
            hap1_ratio = float("nan")
            hap2_ratio = float("nan")
            genotype = "Ambiguous"
        else:
            hap1_ratio = hap1 / shared
            hap2_ratio = hap2 / shared
            genotype = call_genotype(hap1_ratio, hap2_ratio)

        results.append([
            sample, hap1, hap2, shared,
            hap1_ratio, hap2_ratio, genotype
        ])

    columns = [
        "sample",
        "hap1_median",
        "hap2_median",
        "shared_median",
        "hap1_shared_ratio",
        "hap2_shared_ratio",
        "genotype"
    ]

    results_df = pd.DataFrame(results, columns=columns)
    results_df.to_csv(args.output, sep="\t", index=False)

    print(results_df)


if __name__ == "__main__":
    main()
