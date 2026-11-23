# In Silico PCR Analysis Pipeline

## Overview

Snakemake pipeline for performing in silico PCR analysis using primer sequences and reference genome assemblies.

Developed for my genetics honors thesis project.

## Files

- `Snakefile` — Defines the Snakemake workflow.
- `primers.iprecess` — Contains primer information used for in silico PCR analysis.

## Requirements

- Python
- Snakemake
- Any additional software required by the workflow

## Inputs

- Reference genome assemblies
- Primer sequences

Reference genomes and large genomic data files are not included in this repository.

## Workflow

The pipeline performs in silico PCR analysis to identify predicted amplification products from the supplied reference sequences.

## Outputs

The workflow produces predicted PCR amplification results in a .txt format

## Usage

Run the pipeline using Snakemake, with the required input files and software environment configured.

