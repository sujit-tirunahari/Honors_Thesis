# GENESPACE Haplotype Analysis

## Overview

This pipeline uses GENESPACE to compare gene organization and synteny between haplotypes of Muller elements B, C, and D in *Drosophila triauraria*. The analysis examines differences in gene order and conservation between haplotype assemblies.

## How It Works

The pipeline uses Snakemake and GENESPACE to perform the following steps:

1. **Input preparation:** Reference genome assemblies and corresponding BUSCO-derived gene annotations are organized for GENESPACE analysis.
2. **Gene comparison:** GENESPACE uses gene annotations and sequence information to identify homologous genes and investigate conserved gene organization.
3. **Synteny analysis:** MCScanX is used within the GENESPACE workflow to identify conserved genomic regions and compare gene organization between haplotypes.
4. **Haplotype comparisons:** Separate analyses are performed for Muller B, C, and D to investigate differences in synteny between hap1 and hap2.

The repository includes the original and updated GENESPACE Snakemake workflows.

## Input Files

- Reference FASTA assemblies for hap1 and hap2 of Muller B, C, and D.
- BUSCO-derived gene annotations (`.gff`).
- GENESPACE workflow scripts and the associated Conda environment.

Reference genomes and large analysis outputs are not included in this repository.

## Outputs

- Prepared genome assemblies and annotation files for GENESPACE.
- GENESPACE analysis directories containing gene homology and synteny results.
- Log files documenting the execution of GENESPACE analyses.

## Research Context

This pipeline was developed to compare gene organization between haplotypes to help characterize structural differences and identify regions of conserved or rearranged gene order, particularly on Muller element D.

## Software Attribution

The GENESPACE workflow includes third-party R and Bash scripts distributed under the MIT License. 