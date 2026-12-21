## test dataset

- from the mageck demo https://sourceforge.net/p/mageck/wiki/demo/#step-1-download-the-fastq-file
- sample sheet with just two samples: `assets/samplesheet_test.csv`

## BAGEL mouse reference gene sets

The files in `bagel/` come from [Hart Lab's BAGEL repository at `53388ad`](https://github.com/hart-lab/bagel/tree/53388adbb4fb0931e5c9dda135502be19e4555f0).
Nextflow stages them into the BAGEL tasks for `--bagel_species mouse`.
See [the upstream license](bagel/LICENSE).

## DAG

![dag](dag.png)
