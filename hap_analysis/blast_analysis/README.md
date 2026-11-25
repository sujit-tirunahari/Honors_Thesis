# BLAST Analysis of Missing BUSCO Genes

## Overview

This pipeline uses TBLASTN to investigate potentially missing BUSCO genes in the two haplotypes of Muller element D in *Drosophila triauraria*. The analysis searches for homologous sequences that may be present in the genome assemblies despite being classified as missing by BUSCO.

## How It Works

The pipeline uses Snakemake and BLAST to perform the following steps:

1. **Database preparation:** BLAST nucleotide databases are created from the Muller D hap1 and hap2 reference genome assemblies.
2. **Protein sequence alignment:** TBLASTN searches for homologous sequences by aligning protein sequences from missing BUSCO genes against the translated nucleotide assemblies.
3. **Sequence comparison:** Alignment results are generated for each haplotype, including sequence identity, alignment length, E-values, bit scores, and query coverage.

## Input Files

- Reference FASTA assemblies for Muller D hap1 and hap2 (`.fasta`).
- Protein sequences corresponding to potentially missing BUSCO genes (`.faa`).

## Outputs

- Nucleotide BLAST databases for each Muller D haplotype.
- TBLASTN alignment results for hap1 and hap2 (`.tsv`).

## Research Context

This pipeline was developed to search for potentially missing BUSCO genes to help determine whether their absence from BUSCO predictions reflects differences in gene detection or possible differences in genomic sequence content between Muller D haplotypes.