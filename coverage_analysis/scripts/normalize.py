import csv
import statistics

coverage_file = snakemake.input[0]
output_file = snakemake.output[0]
sample_id = snakemake.wildcards.id

sample_name = sample_id.split("_")[0]

SEX_MAP = {
    # Female samples
    "Y1695422": "female",
    "Y1695423": "female",
    "Y1695424": "female",
    "Y1695428": "female",
    "Y1695429": "female",
    "Y1695431": "female",
    "Y1695432": "female",
    "Y1695609": "female",
    # Male samples
    "Y1695430": "male",
    "Y1695610": "male",
    "Y1695611": "male",
    "Y1695617": "male",

}

if sample_name not in SEX_MAP:
    raise ValueError(f"Could not determine sex for sample {sample_id}")

sex = SEX_MAP[sample_name]

rows = []
normalization_values = []

with open(coverage_file, "r") as fin:
    reader = csv.reader(fin, delimiter="\t")

    for row in reader:
        if len(row) < 4:
            continue

        chrom, start, end, mean_cov = row[:4]

        start = int(start)
        end = int(end)
        mean_coverage = float(mean_cov)

        rows.append((chrom, start, end, mean_coverage))

        if "Muller_E" in chrom and start >= 10000000:
            normalization_values.append(mean_coverage)

if not normalization_values:
    raise ValueError(
        f"No Muller_E windows with start >= 10000000 found in {coverage_file}"
    )

normalization_factor = statistics.median(normalization_values)

with open(output_file, "w") as fout:
    fout.write(
        "sample\tsex\tchrom\tstart\tend\tmean_coverage\t"
        "normalized_mean_coverage\n"
    )

    for chrom, start, end, mean_coverage in rows:
        normalized_mean_coverage = mean_coverage / normalization_factor

        fout.write(
            f"{sample_id}\t{sex}\t{chrom}\t{start}\t{end}\t"
            f"{mean_coverage}\t{normalized_mean_coverage}\n"
        )