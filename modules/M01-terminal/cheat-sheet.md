# Finding files in a terminal

A terminal takes typed commands. A path gives a file an address. Relative paths begin at your current folder. Moving a file changes that address.

**Locate** · `find . -name task.txt`

The starting dot limits the search to this practice tree.

**Recover** · `mv incoming/task.txt app/`

Move the original into the existing app directory.

**Inspect** · `cat app/task.txt`

The expected text is ship lesson.

## Interview practice

What does pwd show?

Why can a second move fail?

Check the destination before retrying a move. A missing source can indicate earlier success.
