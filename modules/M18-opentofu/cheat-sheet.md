# Reproducible infrastructure with OpenTofu

Infrastructure as code means recording the desired environment in a file. OpenTofu uses Terraform-style configuration. Its state remembers what it managed last. A plan previews the difference between recorded and requested resources.

**Declare** · `replicas = 2`

Two local server names belong in the inventory. The exercise writes a file inside a container.

**Detect** · `tofu plan -detailed-exitcode`

After a one-server override, exit code 2 means a change is proposed. Code 1 signals an error.

**Converge** · `tofu apply`

Apply the saved repair plan. A fresh plan should exit with 0 and the inventory should contain both names.

## Interview practice

Which command previews proposed changes?

Why inspect the inventory as well as the plan?

The built-in resource tracks its inputs. It cannot observe every manual file edit. The lab checks actual file contents separately.
