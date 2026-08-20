from datetime import date


def application_report(applications, statistics):
    lines = [
        "=" * 72,
        "JOB APPLICATION TRACKER - APPLICATION REPORT",
        "=" * 72,
        f"Generated: {date.today().isoformat()}",
        "",
        f"Total Applications: {statistics['total']}",
        f"Selection Rate: {statistics['selection_rate']:.2f}%",
        f"Interview Rate: {statistics['interview_rate']:.2f}%",
        "",
        "Stage Summary:",
    ]

    for stage, count in sorted(statistics["by_stage"].items()):
        lines.append(f"  {stage}: {count}")

    lines.extend(["", "Application Details:", "-" * 72])

    if not applications:
        lines.append("No applications recorded.")
    else:
        for app in applications:
            lines.extend(
                [
                    f"ID: {app.application_id}",
                    f"Company: {app.company}",
                    f"Role: {app.role}",
                    f"Application Date: {app.application_date}",
                    f"Stage: {app.stage}",
                    f"Location: {app.location or 'N/A'}",
                    f"Job Type: {app.job_type}",
                    f"Follow-up Date: {app.follow_up_date or 'N/A'}",
                    f"Notes: {app.notes or 'N/A'}",
                    "-" * 72,
                ]
            )

    return "\n".join(lines)


def save_report(file_path, applications, statistics):
    content = application_report(applications, statistics)
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)
    return file_path
