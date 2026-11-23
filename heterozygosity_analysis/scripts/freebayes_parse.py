import vcf
import os

try:
    vcf_file = snakemake.input[0]
    out_file = snakemake.output[0]
except NameError:
    vcf_file = "dtri.vcf"
    out_file = "dtri_parsed.tsv"

reader = vcf.Reader(filename=vcf_file)

fh_out = open(out_file, "w")
fh_out.write("sample\tchrom\tpos\tgenotype\n")

for record in reader:

    if ("#Muller_" not in record.CHROM) and ("#Y_scaffold_" not in record.CHROM):
        continue
    for call in record.samples:
        sample = call.sample
        gt = call.data.GT
        if gt is None:
            continue
        gt = gt.replace("|", "/")
        alleles = gt.split("/")
        if len(alleles) != 2:
            continue
        if "." in alleles:
            continue
        fh_out.write(sample + "\t" + record.CHROM + "\t" +
                     str(record.POS) + "\t" + gt + "\n")

fh_out.close()