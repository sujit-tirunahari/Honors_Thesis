# In Silico PCR Analysis Pipeline

## Overview

This pipeline performs in silico PCR analysis using reference genome assemblies and primer sequences to identify predicted PCR amplification products in *Drosophila triauraria*. The analysis allows for computational evaluation of primer pairs and their expected amplification products and locations. 

## How It Works
The pipeline uses Snakemake to perform the following steps:
1. Primer preparation: Primer sequences are provided as input for computational PCR analysis.
2. In silico PCR: Primer sequences are compared against reference genome assemblies to identify potential amplification sites.
3. Amplicon identification: Predicted PCR products are identified based on primer binding locations and orientations.
4. Result processing: Predicted amplification products are processed to determine their genomic locations and expected sizes.

## Input Files
- Reference genome assemblies (`.fasta`).
- Primer sequences and associated parameters (`.iprecess`).
- Snakemake workflow and associated Python scripts.

## Output Files
- Predicted PCR amplification products.
- Genomic locations of predicted primer binding sites and amplification regions.
- Expected amplicon sizes for the tested primer pairs.

## Research Context
This pipeline was developed to evaluate primer pairs targeting genomic differences between haplotypes and identify potential markers to distinguish between haplotype variants through experimental PCR genotyping. 
