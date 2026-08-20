# Job Application Tracker

## 1. Project Title
Job Application Tracker – A Python-Based Application Management System

## 2. Problem Statement
Students and job seekers may apply to many internships and jobs and can lose track of companies, roles, application dates, stages and follow-up dates. This project provides a simple local application to organize and track the complete application pipeline.

## 3. Objective
The objective is to build a functional Python application that demonstrates functions, modular programming, collections, validation, exception handling, file handling, JSON persistence, object-oriented programming, searching, filtering, sorting and reporting.

## 4. Features
- Add job/internship applications
- View all applications
- Search by company, role, location or application ID
- Filter by application stage
- Sort by company, role, application date, stage or follow-up date
- Update application information
- Delete applications with confirmation
- Detect duplicate applications
- Track follow-up dates
- View upcoming follow-ups
- Dashboard with application statistics
- Export a text report
- Persistent JSON storage

## 5. Technologies Used
- Python 3
- Python standard library
- JSON
- unittest

No paid software, API or external service is required.

## 6. Installation / Setup
1. Install Python 3.
2. Extract/open the project folder.
3. Open a terminal in the project directory.
4. No external packages are required.

## 7. How to Run
Run:
```bash
python main.py
```

For tests:
```bash
python -m unittest discover -s tests -v
```

## 8. Project Structure
```text
job_application_tracker/
├── main.py
├── models.py
├── manager.py
├── validators.py
├── storage.py
├── reports.py
├── data/
│   └── applications.json
├── reports/
│   └── application_report.txt
├── tests/
│   └── test_job_tracker.py
├── README.md
├── PROJECT_REPORT.md
└── requirements.txt
```

## 9. Testing Details
The project contains automated tests for:
- Valid application creation
- Invalid dates
- Invalid stages
- Duplicate detection
- Search
- Update
- Delete
- JSON persistence

## 10. Limitations
- The application is local and command-line based.
- It does not connect to job portals.
- It does not automatically retrieve application status.
- It does not send email or notification reminders.

## 11. Future Improvements
- Add a graphical user interface
- Add SQLite database support
- Add calendar integration
- Add reminder notifications
- Add CSV export
- Add charts for application analytics
- Add optional authentication

## 12. Design Approach
The application separates responsibilities into model, validation, storage, management and reporting modules. JSON is used for simple zero-cost local persistence, while classes encapsulate application records and business operations.
