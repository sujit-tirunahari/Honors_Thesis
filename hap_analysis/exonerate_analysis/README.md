# Exonerate Protein-to-Genome Analysis

## Overview

This pipeline uses Exonerate to align candidate protein sequences against the two Muller D haplotype assemblies in *Drosophila triauraria*. The analysis investigates whether homologous sequences of candidate genes can be identified in either haplotype.

## How It Works

The pipeline uses Snakemake and Exonerate to perform the following steps:

1. **Candidate gene selection:** Protein sequences of candidate genes are specified in the configuration file.
2. **Protein-to-genome alignment:** Exonerate uses the `protein2genome` model to align each candidate protein against the Muller D hap1 and hap2 reference assemblies.
3. **Alignment processing:** Exonerate identifies potential genomic matches and generates alignment information, including predicted gene structures and genomic coordinates.
4. **Haplotype comparison:** Alignments from both haplotypes can be compared to investigate differences in candidate gene presence and sequence conservation.

## Input Files

- Reference FASTA assemblies for Muller D hap1 and hap2 (`.fasta`).
- Candidate protein sequences (`.faa` or `.fasta`).
- Configuration file specifying candidate genes and protein sequence locations.

Reference genomes and protein sequence datasets are not included in this repository.

## Outputs

- Protein-to-genome alignment results for each candidate gene and haplotype (`.exonerate.txt`).
- Predicted genomic alignments and GFF annotations within the Exonerate output.

## Research Context

This pipeline was developed to align candidate proteins to both Muller D haplotypes to help investigate potential gene differences between the two haplotypes, particularly for genes that may be relevant to the absence of certain homozygous genotypes.