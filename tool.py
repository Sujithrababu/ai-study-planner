# tools.py
from typing import List, Dict
from datetime import date, timedelta

def simple_calendar_scheduler(
    start_date: str,
    days: int,
    hours_per_day: float,
    modules: List[str],
) -> List[Dict]:
    """
    Simple deterministic scheduler that spreads modules across days.
    Returns a list of dicts: [{"day": 1, "date": "YYYY-MM-DD", "module": "..." , "hours": 3.0}, ...]
    """
    start = date.fromisoformat(start_date)
    schedule = []
    module_idx = 0

    for d in range(1, days + 1):
        current_date = start + timedelta(days=d - 1)
        schedule.append(
            {
                "day": d,
                "date": current_date.isoformat(),
                "module": modules[module_idx],
                "hours": hours_per_day,
            }
        )
        module_idx = (module_idx + 1) % len(modules)

    return schedule
