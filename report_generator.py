from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(
    completed,
    missed,
    profit
):

    doc = SimpleDocTemplate(
        "outputs/schedule_report.pdf"
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Task Scheduler Report",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            f"Total Profit: {profit}",
            styles["Heading2"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            "Completed Tasks",
            styles["Heading2"]
        )
    )

    for task, start, end in completed:

        content.append(
            Paragraph(
                f"{task.task_name} ({start}-{end})",
                styles["BodyText"]
            )
        )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            "Missed Tasks",
            styles["Heading2"]
        )
    )

    for task in missed:

        content.append(
            Paragraph(
                task.task_name,
                styles["BodyText"]
            )
        )

    doc.build(content)