
PROJECT = "/scratch/sat256/hap_analysis/snakemake_pipeline"
LINEAGE = "diptera_odb12.2"

BASE = PROJECT + "/results/v2/busco/"
OUT = PROJECT + "/results/v2/busco_comparisons/"

MULLERS = ["Muller_B", "Muller_C", "Muller_D"]

HEADER = [
    "Muller", "BUSCO_ID", "Present_in",
    "Hap1_status", "Hap2_status", "Predicted_gene_IDs",
    "Chromosome", "BUSCO_start", "BUSCO_end", "Strand",
    "Gene_start", "Gene_end", "Source_GFF", "Gene_match_status"
]


# Read BUSCO results for one haplotype
def read_buscos(sample):
    filename = BASE + sample + "/run_" + LINEAGE + "/full_table.tsv"
    buscos = {}

    with open(filename) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue

            cols = line.strip().split("\t")
            if len(cols) < 2:
                continue

            busco_id = cols[0]
            status = cols[1]

            start = int(cols[3]) if len(cols) > 4 and cols[3].isdigit() else 0
            end = int(cols[4]) if len(cols) > 4 and cols[4].isdigit() else 0

            hit = {
                "status": status,
                "chrom": cols[2] if len(cols) > 2 else "",
                "start": min(start, end),
                "end": max(start, end),
                "strand": cols[5] if len(cols) > 5 else ""
            }

            if busco_id not in buscos:
                buscos[busco_id] = []

            buscos[busco_id].append(hit)

    return buscos


# Determine overall BUSCO status
def get_status(hits):
    statuses = [hit["status"] for hit in hits]

    for status in ["Duplicated", "Complete", "Fragmented"]:
        if status in statuses:
            return status

    return "Missing"


# Read predicted genes from an AUGUSTUS GFF
def read_genes(sample, busco_id):
    filename = BASE + sample + "/run_" + LINEAGE
    filename += "/augustus_output/gff/" + busco_id + ".gff"

    genes = []

    try:
        f = open(filename)
    except FileNotFoundError:
        return genes, filename, "GFF file missing"

    with f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue

            cols = line.strip().split("\t")

            if len(cols) < 9 or cols[2] != "gene":
                continue

            attributes = cols[8]

            # Get gene ID
            if 'gene_id "' in attributes:
                gene_id = attributes.split('gene_id "')[1].split('"')[0]
            elif attributes.startswith("ID="):
                gene_id = attributes.split(";")[0][3:]
            else:
                gene_id = attributes

            start = int(cols[3])
            end = int(cols[4])

            genes.append({
                "id": gene_id,
                "chrom": cols[0],
                "start": min(start, end),
                "end": max(start, end),
                "strand": cols[6]
            })

    return genes, filename, "GFF found"


# Compare haplotypes for each Muller element
all_rows = []

for muller in MULLERS:
    hap1 = read_buscos(muller + ".hap1")
    hap2 = read_buscos(muller + ".hap2")

    rows = []

    for busco_id in sorted(set(hap1) | set(hap2)):
        b1 = hap1.get(busco_id, [{"status": "Missing"}])
        b2 = hap2.get(busco_id, [{"status": "Missing"}])

        s1 = get_status(b1)
        s2 = get_status(b2)

        # Identify BUSCOs present in only one haplotype
        if s1 in ["Complete", "Duplicated"] and s2 == "Missing":
            present = "hap1"
            hits = b1
        elif s2 in ["Complete", "Duplicated"] and s1 == "Missing":
            present = "hap2"
            hits = b2
        else:
            continue

        sample = muller + "." + present
        genes, gff_path, gff_status = read_genes(sample, busco_id)

        for hit in hits:
            if hit["status"] not in ["Complete", "Duplicated"]:
                continue

            matches = []

            for gene in genes:
                if gene["chrom"] != hit["chrom"]:
                    continue

                if hit["strand"] in ["+", "-"] and gene["strand"] in ["+", "-"]:
                    if hit["strand"] != gene["strand"]:
                        continue

                overlap = min(hit["end"], gene["end"]) - max(hit["start"], gene["start"]) + 1

                if overlap > 0:
                    matches.append((gene, overlap))

            matches.sort(key=lambda x: x[1], reverse=True)

            if not matches:
                status = "GFF file missing" if gff_status == "GFF file missing" else "No overlapping gene"
                matches = [(None, 0)]
            elif len(matches) == 1:
                status = "One overlapping gene"
            else:
                status = "Multiple overlapping genes"

            for gene, overlap in matches:
                rows.append([
                    muller, busco_id, present, s1, s2,
                    gene["id"] if gene else "",
                    hit["chrom"], hit["start"], hit["end"], hit["strand"],
                    gene["start"] if gene else "",
                    gene["end"] if gene else "",
                    gff_path, status
                ])

    # Save Muller-specific results
    output = OUT + muller + "_unique_predicted_genes.tsv"

    with open(output, "w") as f:
        f.write("\t".join(HEADER) + "\n")
        for row in rows:
            f.write("\t".join(str(x) for x in row) + "\n")

    all_rows.extend(rows)

    print(muller, "- Unique BUSCOs:", len(set(row[1] for row in rows)))
    print("Output rows:", len(rows))


# Save combined results
output = OUT + "all_unique_predicted_genes.tsv"

with open(output, "w") as f:
    f.write("\t".join(HEADER) + "\n")
    for row in all_rows:
        f.write("\t".join(str(x) for x in row) + "\n")

print("Analysis complete!")
print("Combined results:", output)
