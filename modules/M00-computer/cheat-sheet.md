# Inside a computer

The processor runs instructions. Working memory holds live data while storage keeps files after power loss. A process is one running program.

**Sample** · `ps -eo pid,pcpu,comm`

Each row pairs a process number with its average processor use and name.

**Compare** · `free -h`

Available memory estimates what another program can use without swapping.

**Record** · `df -h .`

Free space applies to the disk holding the current folder.

## Interview practice

Which resource keeps a task file across power loss?

Why repeat a process sample?

Averages hide short bursts. Record the time and repeat before stopping anything.
