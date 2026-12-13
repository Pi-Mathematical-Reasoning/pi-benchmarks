"""Check V2 enrollment separately from the CLI's checkout-relative inputs."""

from pathlib import Path

from pi_benchmarks.cli import main

ROOT = Path(__file__).resolve().parents[1]


def test_only_the_reviewed_production_request_is_present():
    request = ROOT / ".jaws/project.hcl"
    assert not request.parent.is_symlink()
    assert not request.is_symlink()
    for other in ("project.hcl", "jaws.hcl", ".jaws/jaws.hcl"):
        assert not (ROOT / other).exists() and not (ROOT / other).is_symlink()

    # Snapshot the small reviewed request, allowing indentation changes.
    expected = """
        contract_version = "0.18.0"
        project = "pi-benchmarks"
        resource "problems" {
            uses = "private-bucket"
            environment = "prod"
        }
    """
    assert request.read_text().split() == expected.split()


def test_bound_check_still_reads_root_manifests_and_prefix(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PI_BENCHMARKS_BUCKET", "pi-benchmarks-problems")
    monkeypatch.setenv("PI_BENCHMARKS_BUCKET_OWNER", "123456789012")
    assert main(["check", "--root", str(ROOT)]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines
    assert all("s3://pi-benchmarks-problems/data/" in line for line in lines)
