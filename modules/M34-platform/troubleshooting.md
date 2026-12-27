# M34 troubleshooting

Choose the first option to simulate requesting shared storage. The guard refuses the request before the preview writes data. Compare the two database names and retry.

For a second drill request the reserved name `primary` in the session copy of `lab/request.json`. Expect a retry before any service starts. Change the name to `review-17` and verify again.

If the service fails to start, check the dependencies with `./devops doctor` at the root. Expect `[PASS] M34`. Stop the session and retry.
