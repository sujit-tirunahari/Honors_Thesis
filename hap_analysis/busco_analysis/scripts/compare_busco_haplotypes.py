
LINEAGE = "diptera_odb12.2"
BASE = "results/v2/busco/"
OUT = "results/v2/busco_comparisons/"

MULLERS = ["Muller_B", "Muller_C", "Muller_D"]

RANK = {
    "Missing": 0,
    "Fragmented": 1,
    "Complete": 2,
    "Duplicated": 3
}



def read_buscos(sample):
    filename = BASE + sample + "/run_" + LINEAGE + "/full_table.tsv"
    results = {}

    with open(filename) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            cols = line.strip().split("\t")
            if len(cols) < 2 or cols[1] not in RANK:
                continue
            busco_id = cols[0]
            status = cols[1]
            previous = results.get(busco_id, "Missing")
            if RANK[status] > RANK[previous]:
                results[busco_id] = status
    return results



def write_tsv(filename, rows):
    with open(filename, "w") as f:
        f.write("BUSCO_ID\thap1_status\thap2_status\n")

        for row in rows:
            f.write("\t".join(row) + "\n")


summary = []

for muller in MULLERS:
    hap1 = read_buscos(muller + ".hap1")
    hap2 = read_buscos(muller + ".hap2")

    hap1_only = []
    hap2_only = []
    shared = []
    fragmented = []

    for busco_id in sorted(set(hap1) | set(hap2)):
        s1 = hap1.get(busco_id, "Missing")
        s2 = hap2.get(busco_id, "Missing")

        present1 = s1 in ["Complete", "Duplicated"]
        present2 = s2 in ["Complete", "Duplicated"]

        row = [busco_id, s1, s2]

        if present1 and present2:
            shared.append(row)
        elif present1 and s2 == "Missing":
            hap1_only.append(row)
        elif present2 and s1 == "Missing":
            hap2_only.append(row)
        elif s1 == "Fragmented" or s2 == "Fragmented":
            fragmented.append(row)

    write_tsv(OUT + muller + "_hap1_only.tsv", hap1_only)
    write_tsv(OUT + muller + "_hap2_only.tsv", hap2_only)
    write_tsv(OUT + muller + "_shared.tsv", shared)
    write_tsv(OUT + muller + "_fragmented.tsv", fragmented)

    summary.append([
        muller, len(hap1_only), len(hap2_only),
        len(shared), len(fragmented)
    ])

    print(muller)
    print("Hap1 only:", len(hap1_only))
    print("Hap2 only:", len(hap2_only))
    print("Shared:", len(shared))
    print("Fragmented comparisons:", len(fragmented))
    print()


with open(OUT + "summary.tsv", "w") as f:
    f.write("Muller\thap1_only\thap2_only\tshared\tfragmented_comparisons\n")

    for row in summary:
        f.write("\t".join(str(value) for value in row) + "\n")

print("Analysis complete!")
