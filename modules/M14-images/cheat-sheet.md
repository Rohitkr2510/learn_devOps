# Docker layers and users

A Docker image packages files in layers. A container runs a process from that package. Each copied build artifact can increase the download size.

**Build** · `COPY payload /payload`

A disposable build artifact makes the first image larger.

**Trim** · `FROM runtime`

Start again from the application base with only the required files.

**Inspect** · `id -u`

The running process should report 10001. Zero means root.

## Interview practice

What stores an image change?

Why can deleting a file in a later layer leave a large image?

Compare measured image sizes and run an identity check. These test separate properties.
