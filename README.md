# CRISPIN 🍪

**CRISP**r screen sequencing analysis pipel**IN**e

> formerly known as CRUISE

🚧 **This project is under active development. It is not yet ready for production use.** 🚧

[![build](https://github.com/CCBR/CRISPIN/actions/workflows/build.yml/badge.svg)](https://github.com/CCBR/CRISPIN/actions/workflows/build.yml)
[![docs](https://github.com/CCBR/CRISPIN/actions/workflows/docs-mkdocs.yml/badge.svg)](https://ccbr.github.io/CRISPIN/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.13844209.svg)](https://doi.org/10.5281/zenodo.13844209)
[![release](https://img.shields.io/github/v/release/CCBR/CRISPIN?color=blue&label=latest%20release)](https://github.com/CCBR/CRISPIN/releases/latest)

## Set up

CRISPIN is installed on the [Biowulf HPC](#biowulf).
For installation in other execution environments,
refer to the [docs](https://ccbr.github.io/crispin).

### Biowulf

CRISPIN is available on [Biowulf](https://hpc.nih.gov/) in the `ccbrpipeliner` module.
You'll first need to start an interactive session and create a directory from where you'll run crispin.

```sh
# start an interactive node
sinteractive --mem=2g --cpus-per-task=2 --gres=lscratch:200
# make a working directory for your project and go to it
mkdir -p /data/$USER/crisprseq
cd /data/$USER/crisprseq
# load the ccbrpipeliener module
module load ccbrpipeliner
```

## Usage

Initialize and run crispin with test data:

```sh
# copy the crispin config files to your current directory
crispin init
# preview the crispin jobs that will run with the test dataset
crispin run --mode local -profile test -preview
# launch a crispin run on slurm with the test dataset
crispin run --mode slurm -profile test,biowulf
```

To run CRISPIN on your own data, you'll need to create a sample sheet.
Take a look at the example:
[assets/samplesheet_test_biowulf.csv](https://github.com/CCBR/CRISPIN/tree/main/assets/samplesheet_test_biowulf.csv).

The samplesheet header must be `sample,rep,fastq_1,fastq_2,control`.
Leave `control` blank for control samples; each treatment row's `control` value
must match the `sample` basename of a control row in the same sheet. Leave `rep`
blank when it does not apply, and leave `fastq_2` blank for single-end reads.

You'll also need to select an appropriate library for your dataset.
CRISPIN is bundled with several libraries in [assets/lib](https://github.com/CCBR/CRISPIN/tree/main/assets/lib),
or you can download your own.
Once you've created a samplesheet with paths to your fastq files,
run crispin with the `--input` option to specify the path to your sample sheet
and `--library` for the path to your library file:

```sh
crispin run --mode slurm -profile biowulf --input samplesheet.csv --library assets/lib/yusa_library.csv
```

Use `--bagel_species mouse` to select the mouse core-essential and
non-essential gene sets. Human gene sets are the default. To use your own
gene sets, pass `--bagel_core_essential_genes` or `--bagel_non_essential_genes`
with absolute paths visible inside the BAGEL container. drugZ does not use
these reference files.

## Help & Contributing

Come across a **bug**? Open an [issue](https://github.com/CCBR/CRISPIN/issues) and include a minimal reproducible example.

Have a **question**? Ask it in [discussions](https://github.com/CCBR/CRISPIN/discussions).

Want to **contribute** to this project? Check out the [contributing guidelines](https://github.com/CCBR/CRISPIN/tree/main/docs/CONTRIBUTING.md).

## References

This repo was originally generated from the [CCBR Nextflow Template](https://github.com/CCBR/CCBR_NextflowTemplate).
The template takes inspiration from nektool[^1] and the nf-core template.
If you plan to contribute your pipeline to nf-core, don't use this template -- instead follow nf-core's instructions[^2].

[^1]: nektool https://github.com/beardymcjohnface/nektool

[^2]: instructions for nf-core pipelines https://nf-co.re/docs/contributing/tutorials/creating_with_nf_core
