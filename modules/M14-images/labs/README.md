# Practice sequence

## Guided

**Build** · `COPY payload /payload`

A disposable build artifact makes the first image larger.

**Trim** · `FROM runtime`

Start again from the application base with only the required files.

**Inspect** · `id -u`

The running process should report 10001. Zero means root.

## Independent

How do you shrink the task image while keeping its restricted user?

1. Leave build files out of the final stage
2. Copy all build files
3. Run the final process as root

## Advanced

Compare removing the artifact in another layer with excluding it entirely.
