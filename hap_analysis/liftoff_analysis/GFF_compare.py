hap1_file = "/scratch/sat256/hap_analysis/snakemake_pipeline/resource_files/lifton_files/dtri_hap1_v2alpha_lifton_output/liftoff/liftoff.gff3"
hap2_file = "/scratch/sat256/hap_analysis/snakemake_pipeline/resource_files/lifton_files/dtri_hap2_v2alpha_lifton_output/liftoff/liftoff.gff3"

output_file = "/scratch/sat256/hap_analysis/snakemake_pipeline/results/v2/GFF_comparisons/lifton_gene_comparison.csv"


def read_genes(filename):
    genes = {}

    with open(filename) as f:
        for line in f:
            if line.startswith("#"):
                continue

            cols = line.strip().split("\t")

            if len(cols) != 9 or cols[2] != "gene":
                continue

            gene_id = ""
            gene_name = ""

            for item in cols[8].split(";"):
                if item.startswith("ID="):
                    gene_id = item[3:]
                elif item.startswith("Name="):
                    gene_name = item[5:]

            if gene_id:
                genes[gene_id] = [
                    gene_name, cols[0], cols[3],
                    cols[4], cols[6]
                ]

    return genes



hap1 = read_genes(hap1_file)
hap2 = read_genes(hap2_file)

print("Hap1 genes:", len(hap1))
print("Hap2 genes:", len(hap2))



shared = set(hap1) & set(hap2)
hap1_only = set(hap1) - set(hap2)
hap2_only = set(hap2) - set(hap1)

print("Shared genes:", len(shared))
print("Hap1 only:", len(hap1_only))
print("Hap2 only:", len(hap2_only))



with open(output_file, "w") as f:
    f.write("Gene_ID,Gene_Name,Status,Chromosome,Start,End,Strand\n")

    for status, gene_ids, genes in [
        ("Shared", shared, hap1),
        ("Hap1_only", hap1_only, hap1),
        ("Hap2_only", hap2_only, hap2)
    ]:
        for gene_id in gene_ids:
            row = [gene_id, genes[gene_id][0], status] + genes[gene_id][1:]
            f.write(",".join(row) + "\n")

print("Results saved to lifton_gene_comparison.csv")
