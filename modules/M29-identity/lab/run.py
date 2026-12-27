from __main__ import PROJECT, check
from scripts.recovery import Lab
from scripts.recovery.identity import rotate

rotate(Lab(PROJECT), choice, check)
