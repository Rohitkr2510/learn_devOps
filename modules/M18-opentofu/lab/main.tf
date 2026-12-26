variable "replicas" {
  type    = number
  default = 2
}

resource "terraform_data" "servers" {
  triggers_replace = var.replicas
  provisioner "local-exec" {
    command = "printf '%s\\n' \"$HOSTS\" > inventory"
    environment = {
      HOSTS = join("\n", [for i in range(var.replicas) : "web${i + 1}"])
    }
  }
}
