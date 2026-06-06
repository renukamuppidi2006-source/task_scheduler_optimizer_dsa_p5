def calculate_metrics(
    completed,
    missed,
    profit
):

    total = len(completed) + len(missed)

    if total == 0:
        completion_rate = 0
    else:
        completion_rate = (
            len(completed) / total
        ) * 100

    return {
        "total_tasks": total,
        "completed_tasks": len(completed),
        "missed_tasks": len(missed),
        "completion_rate": round(completion_rate, 2),
        "profit": profit
    }

    