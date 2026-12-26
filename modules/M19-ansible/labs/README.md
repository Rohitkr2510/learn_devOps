# Practice sequence

## Guided

**Target** · `ansible-playbook -i inventory`

The inventory names web1 and web2. Each container runs locally for its own name.

**Apply** · `changed=1`

The copy task creates the missing configuration file on each host.

**Repeat** · `changed=0`

Compare both files and both run summaries. A skipped host would give incomplete evidence.

## Independent

Two hosts need the same release setting. Which approach prevents changes on a second run?

1. Append a setting every time
2. Declare the exact contents with the copy module
3. Configure only the first host

## Advanced

Delete the configuration on one host. Predict each host’s next change count.
