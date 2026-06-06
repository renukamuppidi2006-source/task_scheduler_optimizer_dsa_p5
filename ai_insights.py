def generate_insights(completed, missed):

    insights = []

    if len(missed) > 0:
        insights.append(
            f"{len(missed)} task(s) missed deadlines."
        )

        insights.append(
            "Consider increasing resource capacity."
        )

        insights.append(
            "Re-prioritize critical tasks."
        )

    else:
        insights.append(
            "All tasks completed successfully."
        )

    return insights