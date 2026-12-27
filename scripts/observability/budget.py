"""Request-based reliability policy for one closed observation window."""


def assess(total, slow, target=99):
    if not (isinstance(total, int) and isinstance(slow, int) and isinstance(target, int)
            and 0 <= slow <= total and total > 0 and 0 < target <= 100):
        raise ValueError("Expected a nonempty window and a valid whole-percent target")
    allowance = total * (100 - target) // 100
    return {"total": total, "slow": slow, "good_percent": 100 * (total - slow) / total,
            "target": target, "allowed": allowance, "remaining": allowance - slow,
            "decision": "hold" if slow >= allowance else "proceed"}
