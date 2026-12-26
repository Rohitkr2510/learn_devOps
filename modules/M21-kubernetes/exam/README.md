# Independent check

One replica should be running. Which action demonstrates automatic replacement while keeping the desired count at one?

1. Delete the Deployment
2. Delete just the managed pod
3. Scale the Deployment to zero

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M21`. Explain the output in your own words.

Scale to two replicas and record whether a probe succeeds during replacement.
