
PROJECT = "/scratch/sat256/hap_analysis/snakemake_pipeline"
LINEAGE = "diptera_odb12.2"

BASE = PROJECT + "/results/v2/busco/"
OUT = PROJECT + "/results/v2/busco_comparisons/"

INPUT = OUT + "all_unique_predicted_genes.tsv"
OUTPUT = OUT + "all_unique_genes_annotated.tsv"

samples = [
    "Muller_B.hap1", "Muller_B.hap2",
    "Muller_C.hap1", "Muller_C.hap2",
    "Muller_D.hap1", "Muller_D.hap2"
]


all_annotations = {}

for sample in samples:
    filename = BASE + sample + "/run_" + LINEAGE + "/full_table.tsv"
    annotations = {}

    with open(filename) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue

            cols = line.strip().split("\t")

            if len(cols) < 2 or cols[1] == "Missing":
                continue

            busco_id = cols[0]
            description = cols[9] if len(cols) > 9 else ""
            url = cols[8] if len(cols) > 8 else ""

            if busco_id not in annotations:
                annotations[busco_id] = (description, url)
    all_annotations[sample] = annotations


with open(INPUT) as infile, open(OUTPUT, "w") as outfile:
    header = infile.readline().strip()
    outfile.write(header + "\tGene_description\tOrthoDB_URL\n")

    annotated = 0
    missing = 0

    for line in infile:
        if not line.strip():
            continue
        cols = line.rstrip("\n").split("\t")
        headers = header.split("\t")
        muller = cols[headers.index("Muller")]
        hap = cols[headers.index("Present_in")]
        busco_id = cols[headers.index("BUSCO_ID")]
        sample = muller + "." + hap
        description, url = all_annotations.get(sample, {}).get(
            busco_id, ("", "")
        )
        outfile.write(line.rstrip("\n") + "\t" + description + "\t" + url + "\n")
        if description:
            annotated += 1
        else:
            missing += 1

print("Analysis complete!")
print(f"Annotated rows: {annotated}")
print(f"Rows without descriptions: {missing}")
print(f"Output: {OUTPUT}")