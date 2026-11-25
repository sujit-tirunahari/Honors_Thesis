# BUSCO Haplotype Analysis

## Overview

This pipeline uses BUSCO (Benchmarking Universal Single-Copy Orthologs) to assess gene completeness and compare gene content between two haplotypes of Muller elements B, C, and D in *Drosophila triauraria*. The analysis identifies differences in gene detection between haplotypes and examines their associated predicted gene models.

## How It Works

The pipeline uses Snakemake and Python scripts to perform the following steps:

1. **BUSCO analysis:** BUSCO evaluates gene completeness in each haplotype assembly using the `diptera_odb12.2` lineage dataset.
2. **Gene prediction:** Miniprot and AUGUSTUS-based predictions are used to identify gene models associated with BUSCO sequences.
3. **Sequence extraction:** Predicted gene annotations (`.gff`), protein sequences (`.faa`), and coding sequences (`.fna`) are collected for downstream analyses.
4. **Haplotype comparison:** BUSCO IDs are compared between hap1 and hap2 for Muller B, C, and D to identify shared, haplotype-specific, and fragmented BUSCOs.
5. **Gene identification:** Haplotype-specific BUSCOs are matched to predicted genes based on genomic coordinates and overlapping annotations.
6. **Gene annotation:** Available gene descriptions and OrthoDB information are added to the identified BUSCO genes.

## Input Files

- Reference FASTA assemblies for hap1 and hap2 of Muller B, C, and D.
- BUSCO lineage dataset (`diptera_odb12.2`).
- BUSCO result tables (`full_table.tsv`) and predicted gene annotations for downstream comparison.

Reference genomes and large analysis outputs are not included in this repository.

## Outputs

- BUSCO completeness results for individual haplotypes.
- Predicted gene annotations (`.gff`), protein sequences (`.faa`), and coding sequences (`.fna`).
- Haplotype-specific and shared BUSCO comparison tables (`.tsv`).
- Predicted gene comparison tables identifying genes associated with haplotype-specific BUSCOs (`.tsv`).
- Annotated gene tables containing available descriptions and OrthoDB information (`.tsv`).

## Research Context

This pipeline was developed to compare gene completeness and predicted gene content between haplotypes to help identify candidate genetic differences that may contribute to the maintenance of the Muller D inversion polymorphism and the absence of certain homozygous genotypes.