[![Pi: irrationally good at math](https://raw.githubusercontent.com/Pi-Mathematical-Reasoning/pi-branding/main/assets/banner/pi-readme-banner.png)](https://github.com/Pi-Mathematical-Reasoning)

# pi-benchmarks

[![GitHub release](https://img.shields.io/github/v/release/Pi-Mathematical-Reasoning/pi-benchmarks?label=release)](https://github.com/Pi-Mathematical-Reasoning/pi-benchmarks/releases/latest)
[![CI](https://github.com/Pi-Mathematical-Reasoning/pi-benchmarks/actions/workflows/ci.yml/badge.svg?event=pull_request)](https://github.com/Pi-Mathematical-Reasoning/pi-benchmarks/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/Pi-Mathematical-Reasoning/pi-benchmarks/blob/main/LICENSE)

The benchmark data for [Pi](https://github.com/Pi-Mathematical-Reasoning/pi),
mirrored in a private S3 bucket.

Pi pins every benchmark file by SHA-256 and fetches it from a public upstream.
This repository says which of those files are also kept in a bucket of Pi's
own, so the baseline can still be re-run if an upstream disappears. It holds
manifests and tooling. It holds no problem text.

## Status

**Both files are mirrored.** [Jaws](https://github.com/Jaws-Platform/jaws)
v0.71.0 created the bucket on 2026-11-21, and both files were imported and
verified the same day. Pi reads them from the bucket when the shell is signed
in to AWS, and from their upstream otherwise.

## What is mirrored

| Manifest | What it is | Size | Pi uses it as |
| --- | --- | --- | --- |
| [`math-500`](datasets/math-500.toml) | The 500 MATH test problems OpenAI selected for "Let's Verify Step by Step" | 447 KB | The scored benchmark |
| [`math-train-12k`](datasets/math-train-12k.toml) | The 12,000 MATH problems PRM800K trains on: MATH's training split and the test problems not in MATH-500 | 5.1 MB | The source of the 30 development problems |

Each file lives at `data/<name>/<sha256>/<file name>`. A changed file has a new
key, so nothing is ever overwritten. `uv run pi-benchmarks check` prints each
key in the selected bucket.

## How it works

- **[`.jaws/project.hcl`](.jaws/project.hcl)** requests the private, versioned
  `problems` bucket in production. See [JAWS validation](.jaws/README.md).
  [`jaws.yaml`](jaws.yaml) records the legacy bucket and the dataset prefix
  used to derive object keys.
- **A manifest** in `datasets/` names the upstream URL, pinned to a revision,
  and the file's SHA-256, size and license.
- **The owner imports each file.** The V2 binding uses scoped AWS credentials
  and the bucket owner's account for every S3 request.

## Importing a file

For V2, set `PI_BENCHMARKS_BUCKET` and `PI_BENCHMARKS_BUCKET_OWNER` from the
approved binding and select the owner-operated importer profile with
`AWS_PROFILE` or `--profile`. With both binding variables unset, the command
uses the legacy destination from `jaws.yaml` with the selected AWS profile.

Preview the object locations, import, and verify the stored files.

```sh
uv run pi-benchmarks check
uv run pi-benchmarks import math-500
uv run pi-benchmarks import math-train-12k --from ../Pi/data/math-dev-5bb914caa970.parquet
uv run pi-benchmarks verify
```

`import` fetches the upstream, or takes a local copy with `--from` (here, the
checked copy in a `pi` checkout beside this one), and checks it against its
manifest. It uploads only if the key is new, then reads the
object back and checks it again. Running it twice changes nothing.

## Adding a file

1. Add `datasets/<name>.toml` with the upstream URL pinned to a revision, the
   SHA-256, the size in bytes, and what the upstream says about its license.
2. Run `uv run pi-benchmarks check`, then open a pull request.
3. Once it has merged, import it as above.

## Development

The repository uses [uv](https://docs.astral.sh/uv/), which installs the
pinned Python (3.13) and the dependencies:

```sh
uv sync
uv run pytest
uv run ruff check . && uv run ruff format --check .
```

The tests reach neither AWS nor an upstream: a stand-in for the AWS CLI
(`tests/fake_aws.py`) answers on `PATH`.

## Contributing

Every change reaches `main` through a pull request with a Conventional
Commit title, and commits are a single line. [CONTRIBUTING.md](CONTRIBUTING.md)
has the setup and the rules; coding agents read [AGENTS.md](AGENTS.md).

## License

The code in this repository is [MIT](LICENSE). The benchmark files are not in
the repository and keep their own terms, as each manifest records.
