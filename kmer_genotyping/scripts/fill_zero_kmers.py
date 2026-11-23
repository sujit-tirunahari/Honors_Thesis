import argparse

def main():
    parser = argparse.ArgumentParser(
        description="Merge KMC target k-mers with Illumina counts, filling missing k-mers with 0."
    )
    parser.add_argument("target_file", help="Path to target k-mers dump file")
    parser.add_argument("counts_file", help="Path to Illumina k-mer counts dump file")
    parser.add_argument("output_file", help="Path to write the final TSV output")

    args = parser.parse_args()

    counts = {}

    # 1. Read target k-mers and initialize their counts to 0
    with open(args.target_file, "r") as f:
        for line in f:
            parts = line.strip().split()
            if parts:
                counts[parts[0]] = 0

    # 2. Update with observed counts from the Illumina read set
    with open(args.counts_file, "r") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 2:
                kmer, count = parts[0], parts[1]
                if kmer in counts:
                    counts[kmer] = int(count)

    # 3. Write all target k-mers and their counts to output
    with open(args.output_file, "w") as out:
        for kmer, count in counts.items():
            out.write(f"{kmer}\t{count}\n")

if __name__ == "__main__":
    main()
