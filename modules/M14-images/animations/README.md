# Docker layers and users simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Build** · `COPY payload /payload`

A disposable build artifact makes the first image larger.

**Trim** · `FROM runtime`

Start again from the application base with only the required files.

**Inspect** · `id -u`

The running process should report 10001. Zero means root.
