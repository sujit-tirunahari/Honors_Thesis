LINEAGE = "diptera_odb12.2"
BASE = "results/v2/busco"
OUT = "results/v2/busco_comparisons"
MULLERS = ["Muller_B", "Muller_C", "Muller_D"]

HEADER = [
    "Muller", "BUSCO_ID", "Present_in", "Hap1_status", "Hap2_status",
    "Predicted_gene_IDs", "Chromosome", "BUSCO_start", "BUSCO_end",
    "Strand", "Gene_start", "Gene_end", "Source_GFF", "Gene_match_status"
]


def read_buscos(sample):
    filename = f"{BASE}/{sample}/run_{LINEAGE}/full_table.tsv"
    buscos = {}

    with open(filename) as file:
        for line in file:
            if line.startswith("#") or not line.strip():
                continue
            cols = line.rstrip("\n").split("\t")
            if len(cols) < 2:
                continue

            start = end = None
            if len(cols) > 4:
                try:
                    start, end = sorted([int(cols[3]), int(cols[4])])
                except ValueError:
                    pass

            hit = {
                "status": cols[1],
                "chrom": cols[2] if len(cols) > 2 else "",
                "start": start, "end": end,
                "strand": cols[5] if len(cols) > 5 else ""
            }
            buscos.setdefault(cols[0], []).append(hit)

    return buscos


def busco_status(hits):
    for status in ["Duplicated", "Complete", "Fragmented"]:
        if any(hit["status"] == status for hit in hits):
            return status
    return "Missing"


def read_genes(sample, busco_id):
    folder = f"{BASE}/{sample}/run_{LINEAGE}/busco_sequences"
    filenames = [
        f"{folder}/single_copy_busco_sequences/{busco_id}.gff",
        f"{folder}/multi_copy_busco_sequences/{busco_id}.gff"
    ]
    genes = []
    found_files = []

    for filename in filenames:
        try:
            file = open(filename)
        except FileNotFoundError:
            continue
        found_files.append(filename)
        models = []
        cds_groups = {}

        with file:
            for line in file:
                if line.startswith("#") or not line.strip():
                    continue
                cols = line.rstrip("\n").split("\t")
                if len(cols) < 9:
                    continue
                try:
                    start, end = sorted([int(cols[3]), int(cols[4])])
                except ValueError:
                    continue

                feature = cols[2]
                if feature not in ["gene", "mRNA", "transcript", "protein_match", "match", "CDS"]:
                    continue

                attributes = {}
                for item in cols[8].split(";"):
                    item = item.strip()
                    if "=" in item:
                        key, value = item.split("=", 1)
                        attributes[key.strip()] = value.strip().strip('"')
                    elif " " in item:
                        key, value = item.split(" ", 1)
                        attributes[key.strip()] = value.strip().strip('"')

                gene_id = next((attributes[k] for k in ["gene_id", "ID", "Name", "Target", "Parent"]
                                if attributes.get(k)), f"{busco_id}:{cols[0]}:{start}-{end}")
                gene = {"id": gene_id, "chrom": cols[0], "start": start,
                        "end": end, "strand": cols[6], "feature": feature}

                if feature == "CDS":
                    parent = attributes.get("Parent") or attributes.get("gene_id") or attributes.get("ID")
                    if parent:
                        key = (parent, cols[0], cols[6])
                        if key not in cds_groups:
                            cds_groups[key] = gene
                            cds_groups[key]["id"] = parent
                        else:
                            cds_groups[key]["start"] = min(cds_groups[key]["start"], start)
                            cds_groups[key]["end"] = max(cds_groups[key]["end"], end)
                else:
                    models.append(gene)

        for feature in ["gene", "mRNA", "transcript", "protein_match", "match"]:
            chosen = [g for g in models if g["feature"] == feature]
            if chosen:
                genes.extend(chosen)
                break
        else:
            genes.extend(cds_groups.values())

    unique = {}
    for gene in genes:
        key = (gene["id"], gene["chrom"], gene["start"], gene["end"], gene["strand"])
        unique[key] = gene
    return list(unique.values()), ";".join(found_files or filenames), bool(found_files)


all_rows = []
for muller in MULLERS:
    hap1 = read_buscos(muller + ".hap1")
    hap2 = read_buscos(muller + ".hap2")
    rows = []

    for busco_id in sorted(set(hap1) | set(hap2)):
        hits1 = hap1.get(busco_id, [{"status": "Missing"}])
        hits2 = hap2.get(busco_id, [{"status": "Missing"}])
        status1, status2 = busco_status(hits1), busco_status(hits2)

        if status1 in ["Complete", "Duplicated"] and status2 == "Missing":
            hap, hits = "hap1", hits1
        elif status2 in ["Complete", "Duplicated"] and status1 == "Missing":
            hap, hits = "hap2", hits2
        else:
            continue

        genes, gff_path, gff_found = read_genes(f"{muller}.{hap}", busco_id)

        for hit in hits:
            if hit["status"] not in ["Complete", "Duplicated"]:
                continue

            matches = []
            for gene in genes:
                if hit["start"] is None or gene["chrom"] != hit["chrom"]:
                    continue
                if hit["strand"] in ["+", "-"] and gene["strand"] in ["+", "-"]:
                    if hit["strand"] != gene["strand"]:
                        continue
                overlap = min(hit["end"], gene["end"]) - max(hit["start"], gene["start"]) + 1
                if overlap > 0:
                    matches.append((overlap, gene))
            matches.sort(key=lambda pair: -pair[0])

            if not matches:
                status = "No overlapping gene" if gff_found else "GFF file missing"
            elif len(matches) == 1:
                status = "One overlapping gene"
            else:
                status = "Multiple overlapping genes"

            common = [muller, busco_id, hap, status1, status2]
            location = [hit.get("chrom", ""), hit.get("start") if hit.get("start") is not None else "",
                        hit.get("end") if hit.get("end") is not None else "", hit.get("strand", "")]
            for gene in ([g for _, g in matches] if matches else [None]):
                rows.append(common + [gene["id"] if gene else ""] + location + [
                    gene["start"] if gene else "", gene["end"] if gene else "", gff_path, status
                ])

    filename = f"{OUT}/{muller}_unique_predicted_genes.tsv"
    with open(filename, "w") as file:
        file.write("\t".join(HEADER) + "\n")
        for row in rows:
            file.write("\t".join(map(str, row)) + "\n")
    all_rows.extend(rows)
    print(f"{muller}: {len(set(row[1] for row in rows))} unique BUSCOs, {len(rows)} rows")

with open(f"{OUT}/all_unique_predicted_genes.tsv", "w") as file:
    file.write("\t".join(HEADER) + "\n")
    for row in all_rows:
        file.write("\t".join(map(str, row)) + "\n")

print("Analysis complete!")
