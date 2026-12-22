"""Generate deterministic, artificial reads and counts for nf-test."""

import gzip
import math
import random
from pathlib import Path

FIXTURES = Path(__file__).resolve().parent / "generated"
# Labels from the shipped BAGEL reference lists. The count fixture has no sequences.
ESSENTIAL = """
AARS ABCE1 ABCF1 ACTB ACTL6A ACTR10 ACTR2 ADSL ADSS AHCY ALG1 ALG14 ALG2
ANAPC2 ANAPC4 ANAPC5 AQR ARCN1 ARIH1 ARL2 ATP2A2 ATP5F1A ATP5F1B ATP5F1C
ATP5F1D ATP5MG ATP5PO ATP6V0B ATP6V0C ATP6V1A ATP6V1D
""".split()
NONESSENTIAL = """
ABCG8 ACCSL ACTL7A ACTL7B ACTL9 ACTRT1 ADAD1 ADAM18 ADAM2 ADAM20 ADAM30 ADH7
AFM AICDA AIPL1 ALPI ALPG ALX3 AMELX ANKRD30A ANKRD60 ANTXRL APOA4 APOBEC1
APOF AQP12A AQP8 ARGFX ART1 ASB17 ASIC5 ASZ1
""".split()


def main() -> None:
    """Write all fixture inputs to the ignored test fixture directory."""
    FIXTURES.mkdir(exist_ok=True)
    random_source = random.Random(42)
    sequences = ["".join(random_source.choices("ACGT", k=20)) for _ in range(12)]
    library = ["sgRNA,sequence,gene"]
    for guide, sequence in enumerate(sequences):
        library.append(f"toy{guide},{sequence},toy_gene_{guide // 4}")
    (FIXTURES / "library.csv").write_text("\n".join(library) + "\n")

    reads = []
    for guide, sequence in enumerate(sequences):
        read = sequence + "CACACACACA"
        for replicate in range(10):
            reads.append(f"@toy{guide}_{replicate}\n{read}\n+\n{'I' * len(read)}\n")
    compressed_reads = gzip.compress("".join(reads).encode("ascii"), mtime=0)

    samplesheet = ["sample,rep,fastq_1,fastq_2,control"]
    for sample, control in [("control", ""), ("treated", "control")]:
        fastq = FIXTURES / f"{sample}.fastq.gz"
        fastq.write_bytes(compressed_reads)
        samplesheet.append(f"{sample},,{fastq},,{control}")
    (FIXTURES / "samplesheet.csv").write_text("\n".join(samplesheet) + "\n")

    counts = ["sgRNA\tGene\tcontrol\ttreated"]
    fold_changes = ["REAGENT_ID\tGENE\ttreated"]
    for genes, essential in [(ESSENTIAL, True), (NONESSENTIAL, False)]:
        for gene in genes:
            for guide in range(4):
                control = random_source.randrange(120, 450)
                limits = (0.25, 0.85) if essential else (0.6, 1.6)
                ratio = random_source.uniform(*limits)
                counts.append(
                    f"{gene}_{guide}\t{gene}\t{control}\t{int(control * ratio)}"
                )
                fold_changes.append(f"{gene}_{guide}\t{gene}\t{math.log2(ratio):.3f}")
    (FIXTURES / "counts.txt").write_text("\n".join(counts) + "\n")
    (FIXTURES / "counts.foldchange").write_text("\n".join(fold_changes) + "\n")
    (FIXTURES / "scores.bf").write_text("Gene\tBF\nAARS\t2\nABCG8\t-2\n")
    (FIXTURES / "design.txt").write_text(
        "Samples\tbaseline\ttreatment\ncontrol\t1\t0\ntreated\t1\t1\n"
    )


if __name__ == "__main__":
    main()
