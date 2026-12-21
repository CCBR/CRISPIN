"""Tests for validating CRISPIN samplesheets."""

import subprocess
import sys
from pathlib import Path

CHECK_SAMPLESHEET = Path(__file__).resolve().parents[1] / "bin/check_samplesheet.py"
HEADER = "sample,rep,fastq_1,fastq_2,control\n"


def run_check(input_path: Path, output_path: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECK_SAMPLESHEET), str(input_path), str(output_path)],
        check=False,
        capture_output=True,
        text=True,
    )


def test_rejects_control_reference_not_in_samplesheet(tmp_path: Path) -> None:
    input_path = tmp_path / "samplesheet.csv"
    output_path = tmp_path / "validated.csv"
    input_path.write_text(
        HEADER
        + "treated,rep1,data/treated.fastq.gz,,missing_control\n"
        + "control,rep1,data/control.fastq.gz,,\n"
    )

    result = run_check(input_path, output_path)

    assert result.returncode == 1
    assert "Control 'missing_control' for sample 'treated_rep1'" in result.stdout
    assert not output_path.exists()


def test_accepts_control_sample_in_samplesheet(tmp_path: Path) -> None:
    input_path = tmp_path / "samplesheet.csv"
    output_path = tmp_path / "validated.csv"
    input_path.write_text(
        HEADER
        + "treated,rep1,data/treated.fastq.gz,,control\n"
        + "control,rep1,data/control.fastq.gz,,\n"
    )

    result = run_check(input_path, output_path)

    assert result.returncode == 0, result.stdout
    assert "treated_rep1,treated,rep1" in output_path.read_text()
