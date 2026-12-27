# M23 · Cluster delivery

## Assignment

Use the [GitOps lesson](../../modules/M23-gitops/README.md) to define the desired image and two ready pods. A pod is a managed group of containers. Record the Git revision. Predict what should happen if a pod disappears and the running image then differs from Git.

## Reference rehearsal

Follow the [shared setup](../README.md). Run `./devops prepare-cluster` once online to cache tools. Expect a preparation pass. At the repository root run `./devops capstone M23` in Bash.

Look for `Argo CD restored Git under traffic` in the saved timeline and `[PASS] Capstone M23` at the end. On failure, inspect the first failed check in that file before repeating preparation.

## Submit your evidence

Compare the removed pod identity with the ready replacements. Check the sampled requests and confirm the original revision stayed in control. Describe when you would instead change Git.

Include the timeline path and one condition that would stop a release. Take the [independent exam](../../exams/README.md) separately.
