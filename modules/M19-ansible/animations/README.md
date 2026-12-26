# Repeatable configuration with Ansible simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Target** · `ansible-playbook -i inventory`

The inventory names web1 and web2. Each container runs locally for its own name.

**Apply** · `changed=1`

The copy task creates the missing configuration file on each host.

**Repeat** · `changed=0`

Compare both files and both run summaries. A skipped host would give incomplete evidence.
