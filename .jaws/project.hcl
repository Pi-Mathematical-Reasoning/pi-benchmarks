contract_version = "0.16.0"
project          = "pi-benchmarks"

resource "problems" {
  uses        = "private-bucket"
  environment = "prod"
}
