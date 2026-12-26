# Independent check

The pod stays Pending because no node matches training-pool=absent. How do you run it without discarding its data claim?

1. Remove the unnecessary selector
2. Delete the storage claim
3. Restart the same pending pod

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M22`. Explain the output in your own words.

Compare a stopped pod with a deleted claim. Which action risks the data?
