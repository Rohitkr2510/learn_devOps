from __main__ import PROJECT, check
from scripts.recovery import Lab
from scripts.recovery.inventory import inventory

inventory(Lab(PROJECT), choice, check)
