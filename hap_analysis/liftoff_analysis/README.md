# Lifton Gene Annotation Comparison

## Overview

This analysis uses Python to compare gene annotations between the two haplotypes of *Drosophila triauraria*. Gene annotations generated through Lifton (from *Drosophila melanogaster*) are compared to identify genes annotated in both haplotypes and genes annotated in only one haplotype.

## How It Works

1. **GFF parsing:** Reads the Lifton-generated GFF3 annotation files for hap1 and hap2 and extracts gene IDs, names, genomic coordinates, and strand information.
2. **Gene identification:** Organizes annotated genes from each haplotype into dictionaries using their gene IDs.
3. **Haplotype comparison:** Compares gene IDs between haplotypes to classify genes as shared, hap1-only, or hap2-only.
4. **Results generation:** Creates a CSV file containing gene information and classification, along with a summary of the number of genes in each category.

## Input Files

- Lifton-generated GFF3 annotation file for hap1 (`liftoff.gff3`).
- Lifton-generated GFF3 annotation file for hap2 (`liftoff.gff3`).


## Outputs

- `lifton_gene_comparison.csv`: Contains gene IDs, gene names, classification (shared, hap1-only, or hap2-only), chromosome, start and end coordinates, and strand.

## Research Context

This analysis was developed to compare gene annotations between haplotypes to help identify candidate differences in gene content, particularly on Muller element D, that may contribute to the absence of certain homozygous genotypes.
