# Repeatable configuration with Ansible

Ansible runs a playbook, a list of configuration tasks, against machines named in an inventory. Idempotence means repeating a successful run leaves the target unchanged. Here each machine is an isolated Linux container.

**Target** · `ansible-playbook -i inventory`

The inventory names web1 and web2. Each container runs locally for its own name.

**Apply** · `changed=1`

The copy task creates the missing configuration file on each host.

**Repeat** · `changed=0`

Compare both files and both run summaries. A skipped host would give incomplete evidence.

## Interview practice

What lists the managed machines?

Why can a successful command still break idempotence?

Inspect the resulting files and require two successful recaps with zero changes on the second pass.
