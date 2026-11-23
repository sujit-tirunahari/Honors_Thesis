# K-mer-Based Haplotype Genotyping

## Overview

This pipeline uses k-mer analysis to identify and classify haplotypes in *Drosophila triauraria* using whole-genome sequencing data. The analysis focuses on distinguishing two haplotypes of Muller element D.

## How It Works

The pipeline uses Snakemake to perform the following steps:

1. **Reference k-mer identification:** KMC identifies 21-mers from two reference haplotype assemblies, which are separated into hap1-specific, hap2-specific, and shared k-mers.
2. **Sample k-mer counting:** KMC counts k-mers in Illumina sequencing reads and determines the abundance of each reference k-mer category.
3. **Count processing:** Missing reference k-mers are assigned counts of zero.
4. **Genotype classification:** Median haplotype-specific k-mer counts are normalized by the median shared k-mer count to classify samples as homozygous for either haplotype, heterozygous, or ambiguous.
5. **Visualization:** Boxplots are generated to compare the distributions of k-mer counts across samples.

## Input Files

- Two reference FASTA assemblies representing Muller D haplotypes 1 and 2.
- Illumina FASTQ or FASTA files containing sequencing reads from individual samples.
- Configuration file specifying sample information and file paths.

Reference genomes and sequencing data are not included in this repository.

## Outputs

- Haplotype-specific and shared k-mer databases.
- Sample-specific k-mer count tables (`.tsv`).
- Genotype classification table (`kmer_genotypes.tsv`).
- K-mer count boxplots (`.png`).

## Research Context

This pipeline was developed as part of an honors thesis investigating persistent heterozygosity and inversion polymorphism on Muller element D in *Drosophila triauraria*. K-mer-based genotyping provides a method for identifying haplotype combinations in sequenced individuals and studying the inheritance of the two haplotypes.
