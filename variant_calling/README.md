# Whole-Genome Variant Calling Pipeline

## Overview

This pipeline processes Illumina whole-genome sequencing data to identify genetic variants in *Drosophila triauraria*. Separate Snakemake workflows were developed for paired-end and single-end sequencing datasets.

## How It Works

The pipeline uses Snakemake to perform the following steps:

1. **Read trimming:** Fastp removes low-quality regions from raw Illumina sequencing reads.
2. **Read alignment:** Bowtie2 aligns the trimmed reads to the *D. triauraria* reference genome.
3. **Duplicate marking:** Sambamba identifies and marks duplicate reads in the aligned BAM files.
4. **BAM processing:** Individual BAM files are merged and indexed for downstream variant calling.
5. **Variant calling:** FreeBayes identifies genetic variants across genomic regions, which are processed in chunks and combined using BCFtools.
6. **Variant filtering:** VCFtools utilities and BCFtools apply quality and genotype-level filters to the identified variants.

Both pipelines follow the same general workflow, with different read-processing and alignment commands to accommodate paired-end and single-end sequencing data.

## Input Files

- *D. triauraria* reference genome assembly (`.fasta`).
- Illumina FASTQ files containing paired-end or single-end sequencing reads.
- Genomic region definitions for chunked variant calling.

Reference genomes and sequencing data are not included in this repository.

## Outputs

- Trimmed sequencing reads (`.fastq.gz`).
- Aligned and duplicate-marked BAM files (`.bam`).
- Unfiltered variant calls (`.vcf`).
- Filtered variant calls (`.vcf`).

## Research Context

This pipeline was developed as part of an honors thesis investigating persistent heterozygosity and inversion polymorphism in *Drosophila triauraria*. The identified genetic variants provide a basis for characterizing patterns of heterozygosity across the genome, particularly on Muller element D, and for downstream genotype and population genetic analyses.