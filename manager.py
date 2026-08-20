from datetime import date
from models import JobApplication
from validators import (
    validate_application_id,
    validate_date,
    validate_required,
    validate_stage,
)


class JobApplicationManager:
    def __init__(self, storage):
        self.storage = storage
        self.applications = [
            JobApplication.from_dict(item) for item in storage.load()
        ]

    def _save(self):
        self.storage.save([app.to_dict() for app in self.applications])

    def _generate_id(self):
        numbers = []
        for app in self.applications:
            if app.application_id.startswith("APP"):
                try:
                    numbers.append(int(app.application_id[3:]))
                except ValueError:
                    pass
        next_number = max(numbers, default=0) + 1
        return f"APP{next_number:03d}"

    def add_application(
        self,
        company,
        role,
        application_date,
        stage,
        location="",
        job_type="Internship",
        follow_up_date="",
        notes="",
    ):
        company = validate_required(company, "Company")
        role = validate_required(role, "Role")
        application_date = validate_date(application_date, "Application date")
        stage = validate_stage(stage)
        location = str(location).strip()
        job_type = str(job_type).strip() or "Internship"
        follow_up_date = validate_date(
            follow_up_date, "Follow-up date", allow_empty=True
        )
        notes = str(notes).strip()

        duplicate = any(
            app.company.casefold() == company.casefold()
            and app.role.casefold() == role.casefold()
            and app.application_date == application_date
            for app in self.applications
        )
        if duplicate:
            raise ValueError(
                "Duplicate application: same company, role and date already exists."
            )

        application = JobApplication(
            application_id=self._generate_id(),
            company=company,
            role=role,
            application_date=application_date,
            stage=stage,
            location=location,
            job_type=job_type,
            follow_up_date=follow_up_date,
            notes=notes,
        )
        self.applications.append(application)
        self._save()
        return application

    def get_all(self):
        return list(self.applications)

    def get_by_id(self, application_id):
        application_id = validate_application_id(application_id)
        for app in self.applications:
            if app.application_id == application_id:
                return app
        return None

    def search(self, keyword):
        keyword = str(keyword).strip().casefold()
        if not keyword:
            return []
        return [
            app
            for app in self.applications
            if keyword in app.company.casefold()
            or keyword in app.role.casefold()
            or keyword in app.application_id.casefold()
            or keyword in app.location.casefold()
        ]

    def filter_by_stage(self, stage):
        stage = validate_stage(stage)
        return [app for app in self.applications if app.stage == stage]

    def sort_by(self, field, reverse=False):
        allowed = {
            "company": lambda a: a.company.casefold(),
            "role": lambda a: a.role.casefold(),
            "application_date": lambda a: a.application_date,
            "stage": lambda a: a.stage.casefold(),
            "follow_up_date": lambda a: a.follow_up_date or "9999-12-31",
        }
        if field not in allowed:
            raise ValueError(
                "Invalid sort field. Use company, role, application_date, stage, or follow_up_date."
            )
        return sorted(self.applications, key=allowed[field], reverse=reverse)

    def update_application(self, application_id, **changes):
        app = self.get_by_id(application_id)
        if app is None:
            raise ValueError("Application ID not found.")

        if "company" in changes:
            app.company = validate_required(changes["company"], "Company")
        if "role" in changes:
            app.role = validate_required(changes["role"], "Role")
        if "application_date" in changes:
            app.application_date = validate_date(
                changes["application_date"], "Application date"
            )
        if "stage" in changes:
            app.stage = validate_stage(changes["stage"])
        if "location" in changes:
            app.location = str(changes["location"]).strip()
        if "job_type" in changes:
            app.job_type = str(changes["job_type"]).strip() or "Internship"
        if "follow_up_date" in changes:
            app.follow_up_date = validate_date(
                changes["follow_up_date"], "Follow-up date", allow_empty=True
            )
        if "notes" in changes:
            app.notes = str(changes["notes"]).strip()

        self._save()
        return app

    def delete_application(self, application_id):
        app = self.get_by_id(application_id)
        if app is None:
            raise ValueError("Application ID not found.")
        self.applications.remove(app)
        self._save()
        return app

    def upcoming_followups(self, reference_date=None):
        if reference_date is None:
            reference_date = date.today().isoformat()

        return [
            app
            for app in self.applications
            if app.follow_up_date and app.follow_up_date >= reference_date
            and app.stage not in {"Rejected", "Withdrawn", "Selected"}
        ]

    def statistics(self):
        counts = {}
        for app in self.applications:
            counts[app.stage] = counts.get(app.stage, 0) + 1

        total = len(self.applications)
        selected = counts.get("Selected", 0)
        interviews = counts.get("Interview", 0)

        return {
            "total": total,
            "by_stage": counts,
            "selection_rate": (selected / total * 100) if total else 0.0,
            "interview_rate": (interviews / total * 100) if total else 0.0,
        }
