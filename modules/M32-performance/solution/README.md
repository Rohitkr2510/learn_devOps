# Worked solution

Choose 2 · The highest tested rate that still meets the target. If 20 passes and 40 fails, reserving 20 percent of 20 gives a planning rate of 16 requests per second.

After starting this session, run `./devops lab verify M32 --choice 2`. Expect `[PASS] Verified M32`.

The lab adds a 40 millisecond delay in a single lane in front of the real task service. Even without other costs this lane can admit only about 25 requests per second. Timing starts at the planned arrival so late starts count. Short samples estimate a boundary on this machine only.
