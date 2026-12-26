# Worked repair

Choose 3 · One shared database file. Compare the exact row with the saved response.

After starting this lab, run `./devops lab verify M13 --choice 3`. Expect `[PASS] Verified M13`.

A durable write must be committed and the next worker must open the same store.
