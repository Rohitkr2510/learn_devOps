# M32 · Performance engineering and capacity planning

Capacity is the traffic a service can handle while meeting a target. Measure the slow end of response times as demand rises.

Imagine a single checkout lane. When customers arrive faster than the cashier works, waiting time grows even if nobody leaves.

## Before you begin

Continue from M31. Use Bash at the repository root on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Run `./devops setup` once online for M32. Expect `[PASS] Installed app dependencies`. Both labs then run locally.

## Predict the outcome

The 95th percentile exceeds 150 milliseconds. What should you use for a first capacity estimate?

1. The fastest single response
2. The highest tested rate that still meets the target
3. The first rate above the limit

Watch the [animated steps](slides.html). The commands in the illustrations describe the temporary lab. Use the launcher for the actual experiment.

## Read the evidence

The lab adds a 40 millisecond delay in a single lane in front of the real task service. Even without other costs this lane can admit only about 25 requests per second. Timing starts at the planned arrival so late starts count. Short samples estimate a boundary on this machine only.

**Offer traffic** · `10 → 20 → 40 requests per second`

Each step schedules 20 reads of the local task list.

**Measure waiting** · `p95 = sorted sample 19 of 20`

The 95th percentile (p95) includes waiting behind earlier requests.

**Reserve room** · `20 × 0.8 = 16`

If 20 passes and 40 fails, reserving 20 percent of 20 gives a planning rate of 16 requests per second.

## Run the exercise

In the learning dashboard choose **Performance and chaos**, open this module and start the lab. Select one response and verify. The terminal path uses a separate session.

```bash
./devops lab start M32
```

Expect three choices and a session path. Replace N with your chosen number.

```bash
./devops lab verify M32 --choice N
```

Read the evidence before the final `[PASS] Verified M32` or retry hint. Each attempt uses disposable resources. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M32
```

Expect the session to be removed.

## Independent investigation

Run three times. Record the first failing rate and choose a conservative rate using the lowest passing ceiling across runs.

## Take it further

Try an extra step of 25 in a private copy. Explain how a longer burst can change the result near saturation.
