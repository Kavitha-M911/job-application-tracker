import os
from storage import JSONStorage
from manager import JobApplicationManager
from models import VALID_STAGES
from reports import save_report


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "applications.json")
REPORT_FILE = os.path.join(BASE_DIR, "reports", "application_report.txt")


def print_header(title):
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


def display_applications(applications):
    if not applications:
        print("\nNo applications found.")
        return

    print()
    for app in applications:
        print(
            f"{app.application_id} | {app.company} | {app.role} | "
            f"{app.application_date} | {app.stage}"
        )


def add_application(manager):
    print_header("ADD APPLICATION")
    try:
        company = input("Company: ")
        role = input("Role: ")
        application_date = input("Application date (YYYY-MM-DD): ")
        print("Stages:", ", ".join(VALID_STAGES))
        stage = input("Stage: ")
        location = input("Location: ")
        job_type = input("Job type [Internship]: ") or "Internship"
        follow_up_date = input("Follow-up date (YYYY-MM-DD, optional): ")
        notes = input("Notes (optional): ")

        app = manager.add_application(
            company,
            role,
            application_date,
            stage,
            location,
            job_type,
            follow_up_date,
            notes,
        )
        print(f"\nApplication added successfully. ID: {app.application_id}")
    except ValueError as error:
        print(f"\nError: {error}")


def update_application(manager):
    print_header("UPDATE APPLICATION")
    application_id = input("Application ID: ").strip().upper()
    app = manager.get_by_id(application_id)

    if not app:
        print("Application ID not found.")
        return

    print("Press Enter to keep the current value.")
    changes = {}

    value = input(f"Company [{app.company}]: ").strip()
    if value:
        changes["company"] = value

    value = input(f"Role [{app.role}]: ").strip()
    if value:
        changes["role"] = value

    value = input(f"Application date [{app.application_date}]: ").strip()
    if value:
        changes["application_date"] = value

    value = input(f"Stage [{app.stage}]: ").strip()
    if value:
        changes["stage"] = value

    value = input(f"Location [{app.location}]: ").strip()
    if value:
        changes["location"] = value

    value = input(f"Job type [{app.job_type}]: ").strip()
    if value:
        changes["job_type"] = value

    value = input(
        f"Follow-up date [{app.follow_up_date or 'none'}] "
        "(enter '-' to clear): "
    ).strip()
    if value == "-":
        changes["follow_up_date"] = ""
    elif value:
        changes["follow_up_date"] = value

    value = input(f"Notes [{app.notes or 'none'}]: ").strip()
    if value:
        changes["notes"] = value

    try:
        manager.update_application(application_id, **changes)
        print("Application updated successfully.")
    except ValueError as error:
        print(f"Error: {error}")


def search_applications(manager):
    print_header("SEARCH")
    keyword = input("Enter company, role, location or ID: ")
    display_applications(manager.search(keyword))


def filter_applications(manager):
    print_header("FILTER BY STAGE")
    print("Available:", ", ".join(VALID_STAGES))
    stage = input("Stage: ")
    try:
        display_applications(manager.filter_by_stage(stage))
    except ValueError as error:
        print(f"Error: {error}")


def sort_applications(manager):
    print_header("SORT APPLICATIONS")
    print("1. Company")
    print("2. Role")
    print("3. Application date")
    print("4. Stage")
    print("5. Follow-up date")
    choice = input("Choose: ").strip()

    fields = {
        "1": "company",
        "2": "role",
        "3": "application_date",
        "4": "stage",
        "5": "follow_up_date",
    }

    if choice not in fields:
        print("Invalid choice.")
        return

    reverse = input("Descending order? (y/n): ").strip().lower() == "y"
    try:
        display_applications(manager.sort_by(fields[choice], reverse))
    except ValueError as error:
        print(f"Error: {error}")


def delete_application(manager):
    print_header("DELETE APPLICATION")
    application_id = input("Application ID: ").strip().upper()
    app = manager.get_by_id(application_id)

    if not app:
        print("Application ID not found.")
        return

    confirmation = input(
        f"Delete {app.company} - {app.role}? (y/n): "
    ).strip().lower()

    if confirmation == "y":
        try:
            manager.delete_application(application_id)
            print("Application deleted.")
        except ValueError as error:
            print(f"Error: {error}")
    else:
        print("Deletion cancelled.")


def dashboard(manager):
    print_header("APPLICATION DASHBOARD")
    stats = manager.statistics()

    print(f"Total Applications : {stats['total']}")
    print(f"Selection Rate     : {stats['selection_rate']:.2f}%")
    print(f"Interview Rate     : {stats['interview_rate']:.2f}%")
    print("\nStage Summary:")

    if not stats["by_stage"]:
        print("No applications recorded.")
    else:
        for stage in VALID_STAGES:
            print(f"{stage:15}: {stats['by_stage'].get(stage, 0)}")


def upcoming_followups(manager):
    print_header("UPCOMING FOLLOW-UPS")
    display_applications(manager.upcoming_followups())


def export_report(manager):
    try:
        path = save_report(REPORT_FILE, manager.get_all(), manager.statistics())
        print(f"\nReport exported successfully: {path}")
    except OSError as error:
        print(f"Unable to save report: {error}")


def main():
    storage = JSONStorage(DATA_FILE)
    manager = JobApplicationManager(storage)

    while True:
        print_header("JOB APPLICATION TRACKER")
        print("1. Add Application")
        print("2. View All Applications")
        print("3. Search Applications")
        print("4. Filter Applications")
        print("5. Sort Applications")
        print("6. Update Application")
        print("7. Delete Application")
        print("8. View Upcoming Follow-ups")
        print("9. Dashboard / Statistics")
        print("10. Export Report")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_application(manager)
        elif choice == "2":
            display_applications(manager.get_all())
        elif choice == "3":
            search_applications(manager)
        elif choice == "4":
            filter_applications(manager)
        elif choice == "5":
            sort_applications(manager)
        elif choice == "6":
            update_application(manager)
        elif choice == "7":
            delete_application(manager)
        elif choice == "8":
            upcoming_followups(manager)
        elif choice == "9":
            dashboard(manager)
        elif choice == "10":
            export_report(manager)
        elif choice == "0":
            print("\nThank you for using Job Application Tracker.")
            break
        else:
            print("\nInvalid choice. Please select a menu option.")

        if choice != "0":
            input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    main()
