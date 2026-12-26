from __main__ import check, run, ROOT, LAB, PROJECT

import runpy

runpy.run_path(str(ROOT / "scripts/stack_lab.py"), init_globals={"choice": choice})
