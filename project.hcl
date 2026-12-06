contract_version = "0.10.0"
project          = "pi-benchmarks"

resource "problems" {
  uses        = "private-bucket"
  environment = "prod"
}
