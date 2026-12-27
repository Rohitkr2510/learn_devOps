from __main__ import PROJECT, check
from scripts.recovery import Lab
from scripts.recovery.database import replicate

replicate(Lab(PROJECT), choice, check)
