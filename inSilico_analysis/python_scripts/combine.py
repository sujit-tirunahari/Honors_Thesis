import os

# Snakemake I/O
input_files = list(snakemake.input)   # e.g., ["dtri_hap1.txt", "dtri_hap2.txt", ...]
output_file = snakemake.output[0]     # e.g., "ipcress_comparison.tsv"

all_results = {}

# Parse each input file into {primer: [product_lengths]}
for file in input_files:
    hap_name = os.path.basename(file).replace(".txt", "")
    results = {}

    fh = open(file, "r", encoding="utf-8")
    lines = fh.readlines()
    fh.close()

    current_primer = None
    for raw in lines:
        line = raw.strip()

        # capture primer pair name from "Experiment:"
        if line.startswith("Experiment:"):
            current_primer = line.split("Experiment:", 1)[1].strip()
            if current_primer not in results:
                results[current_primer] = []

        # capture product length from "Product:"
        if line.startswith("Product:") and current_primer:
            # e.g. "Product: 383 bp (range 50-10000)" → take number token
            toks = line.split()
            if len(toks) >= 2:
                results[current_primer].append(toks[1])  # number only (no "bp")

    all_results[hap_name] = results

# Collect unique primers in insertion order
all_primers = []
for hap_data in all_results.values():
    for primer in hap_data.keys():
        if primer not in all_primers:
            all_primers.append(primer)

# Determine max # of products per hap (to size columns p1..pN)
max_products = {}
for hap, hap_data in all_results.items():
    m = 0
    for vals in hap_data.values():
        if len(vals) > m:
            m = len(vals)
    max_products[hap] = m

# Build TSV header
sep = "\t"
header = ["Primer"]
for hap in all_results:
    for i in range(1, max_products[hap] + 1):
        header.append(f"{hap}_p{i}")

# Write TSV
fh1 = open(output_file, "w", encoding="utf-8", newline="")
fh1.write(sep.join(header) + "\n")

for primer in all_primers:
    row = [primer]
    for hap in all_results:
        products = all_results[hap].get(primer, [])
        for i in range(1, max_products[hap] + 1):
            if i <= len(products):
                row.append(str(products[i - 1]) + " bp")  # keep "bp"; remove if you want raw ints
            else:
                row.append("")
    fh1.write(sep.join(row) + "\n")

fh1.close()