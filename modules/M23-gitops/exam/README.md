# Independent check

Someone sets an unavailable image on the live Deployment. Git still has a working version. Which action proves automatic drift recovery?

1. Commit the missing image to Git
2. Disable the controller
3. Keep Git unchanged and observe self-healing

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M23`. Explain the output in your own words.

Explain how to recover a broken Git revision without fighting the reconciliation loop.
