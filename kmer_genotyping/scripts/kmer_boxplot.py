
import argparse
import pandas as pd
import matplotlib.pyplot as plt


def get_stats(filename):
    df = pd.read_csv(filename, sep="\t", header=None)
    counts = df[1]

    q1 = counts.quantile(0.25)
    median = counts.median()
    q3 = counts.quantile(0.75)
    iqr = q3 - q1

    lower = counts[counts >= q1 - 1.5 * iqr].min()
    upper = counts[counts <= q3 + 1.5 * iqr].max()

    return {
        "med": median,
        "q1": q1,
        "q3": q3,
        "whislo": lower,
        "whishi": upper,
        "fliers": []
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--hap1", nargs="+", required=True)
    parser.add_argument("--hap2", nargs="+", required=True)
    parser.add_argument("--shared", nargs="+", required=True)
    parser.add_argument("--samples", nargs="+", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    fig, ax = plt.subplots(figsize=(16, 7))

    groups = [
        (args.shared, -0.25, "lightgray", "Shared"),
        (args.hap1, 0, "steelblue", "Hap1 Specific"),
        (args.hap2, 0.25, "darkorange", "Hap2 Specific")
    ]

    for files, offset, color, label in groups:
        stats = [get_stats(file) for file in files]
        positions = [i + offset for i in range(1, len(files) + 1)]

        boxes = ax.bxp(
            stats,
            positions=positions,
            widths=0.2,
            patch_artist=True,
            showfliers=False
        )

        for box in boxes["boxes"]:
            box.set_facecolor(color)

        boxes["boxes"][0].set_label(label)

    ax.set_xticks(range(1, len(args.samples) + 1))
    ax.set_xticklabels(args.samples, rotation=45, ha="right")

    ax.set_xlabel("Sample")
    ax.set_ylabel("K-mer count")
    ax.set_title("Muller D k-mer counts")
    ax.legend()

    plt.tight_layout()
    plt.savefig(args.output, dpi=300)
    plt.close()


if __name__ == "__main__":
    main()
