# Principal Component Analysis (PCA)

## Overview

This pipeline performs principal component analysis (PCA) on whole-genome sequencing data from *Drosophila triauraria* to examine patterns of genetic variation among individuals. Two approaches are used: genome-wide PCA and windowed PCA along Muller element D.

## How It Works

The pipeline uses Snakemake to perform the following analyses:

1. **Genome-wide PCA:** A Python script (`vcf_pca.py`) processes genetic variants from filtered VCF files to calculate principal components and visualize genetic variation among samples.
2. **Windowed PCA:** WinPCA analyzes genetic variation along Muller element D to examine how patterns of genetic similarity differ across genomic regions.
3. **Visualization:** PCA plots are generated to visualize relationships among samples based on their genetic variation.

## Input Files

- Filtered VCF files containing genetic variants (`.vcf.gz`).
- Corresponding VCF index files (`.tbi`).
- Reference genome index (`.fai`) for the windowed PCA workflow.

Reference genomes and sequencing data are not included in this repository.

## Outputs

- Principal component scores and associated PCA data (`.tsv.gz`).
- Genome-wide PCA plots (`.html`).
- Windowed PCA statistics and principal component data (`.tsv.gz`).
- Interactive windowed PCA plots along Muller D (`.html`).

## Research Context

This pipeline used PCA to examine genetic variation among individuals. The windowed PCA analysis allows for a more localized analysis of genetic relationships along Muller element D, where a complex inversion polymorphism is present.