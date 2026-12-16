"""Standalone FPSR example using fictional records. Run with Python 3.10+."""
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Attempt:
    inspection: str  # Stable across retries
    mask_type: str
    number: int
    passed: bool


def summarize(attempts: list[Attempt], *, missing_logs: set[str]) -> dict[str, tuple[int, int]]:
    """Count first passes and eligible inspections by mask type and overall.

    Upstream collection supplies the log coverage check independently of
    inspection counts. A tool with complete logs can have no eligible runs.
    """
    if missing_logs:
        raise ValueError("Report held: missing logs for " + ", ".join(sorted(missing_logs)))

    by_inspection = defaultdict(dict)
    for attempt in attempts:
        if attempt.number < 1 or type(attempt.passed) is not bool:
            raise ValueError(f"Invalid attempt: {attempt.inspection}")
        history = by_inspection[attempt.inspection]
        previous = history.setdefault(attempt.number, attempt)
        if previous != attempt:
            raise ValueError(f"Conflicting results for {attempt.inspection}")

    totals = defaultdict(lambda: [0, 0])
    for inspection, history in by_inspection.items():
        if 1 not in history:
            raise ValueError(f"Missing first attempt for {inspection}")
        first = history[1]
        if any(event.mask_type != first.mask_type for event in history.values()):
            raise ValueError(f"Inconsistent mask type for {inspection}")
        totals[first.mask_type][0] += int(first.passed)
        totals[first.mask_type][1] += 1

    rows = {name: (n, total) for name, (n, total) in totals.items()}
    rows["Overall"] = (sum(n for n, _ in rows.values()), len(by_inspection))
    return rows


def sample() -> list[Attempt]:
    rows = [Attempt(f"A{i}", "Type A", 1, True) for i in range(1, 7)]
    rows += [Attempt(f"B{i}", "Type B", 1, i <= 2) for i in range(1, 5)]
    # A retry succeeds. A repeated export also duplicates one record.
    return rows + [Attempt("B3", "Type B", 2, True), rows[0]]


if __name__ == "__main__":
    for label, (passed, eligible) in summarize(sample(), missing_logs=set()).items():
        rate = f"{passed / eligible:.1%}" if eligible else "N/A"
        print(f"{label:<10} {passed}/{eligible}  {rate}")

