# Worked repair

Choose 1 · Apply the default configuration and plan again. Apply the saved repair plan. A fresh plan should exit with 0 and the inventory should contain both names.

After starting this lab, run `./devops lab verify M18 --choice 1`. Expect `[PASS] Verified M18`.

The built-in resource tracks its inputs. It cannot observe every manual file edit. The lab checks actual file contents separately.
