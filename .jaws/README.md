# JAWS problems request

Pi Benchmarks owns the private, versioned `problems` bucket in Production.
The [CLI](../src/pi_benchmarks/cli.py) still takes the checkout root for
[manifests](../datasets/) and the V1 [jaws.yaml](../jaws.yaml) prefix.
The [approved binding](../README.md#importing-a-file) supplies both the V2
bucket and its expected owner. If both variables are absent the CLI
uses the legacy destination. A partial binding fails. Only the owner imports data.

[project.hcl](project.hcl) is the only V2 request. The owner controls the
production grant, approval and recovery. Keep the declaration at its exact
hidden path in a config checkout. Leave local logs and evidence out.

From the repository root, run the offline test. To validate with Core
v0.24.0, set `PLATFORM_HCL` to the platform file in a separate trusted
owner checkout.

```sh
uv run pytest .jaws/test_project.py
jaws core validate --platform "$PLATFORM_HCL" --project .jaws/project.hcl
```

For older revisions use `--project project.hcl`. A missing or invalid
request should stop validation. No job or storage change is needed.
