# Project Report: Job Application Tracker

## 1. Introduction
The Job Application Tracker is a local Python application designed to help users maintain a structured record of internship and job applications.

## 2. Problem Understanding
Applying to multiple organizations creates a need to track company names, roles, application dates, current stages, locations and follow-up dates. The selected project from the challenge library is intended to provide a searchable application pipeline.

## 3. Objectives
- Store application records.
- Validate user input.
- Prevent duplicate applications.
- Search, filter and sort records.
- Update and delete records.
- Persist records using JSON.
- Produce useful application statistics.
- Generate a text report.
- Demonstrate core Python programming concepts.

## 4. Proposed Approach
A modular command-line architecture was selected. The program is divided into:
- `models.py` for the application data model.
- `validators.py` for validation.
- `storage.py` for JSON persistence.
- `manager.py` for application operations and business logic.
- `reports.py` for report generation.
- `main.py` for the user interface and menu.
- `tests/` for automated testing.

## 5. Data Structures
A list stores multiple application objects. Each application is represented as a dataclass object and can be converted to a dictionary for JSON storage. Dictionaries are also used for stage statistics.

## 6. Object-Oriented Design
`JobApplication` represents a single application record. `JobApplicationManager` controls application operations such as add, search, update, delete, filtering, sorting and statistics.

## 7. Validation
The system validates:
- Required company and role fields.
- Application ID.
- Date format.
- Application stage.
- Duplicate application records.

## 8. Exception Handling
Invalid user input is handled using `ValueError`. File-related problems are handled around JSON loading and report generation. The application continues running after recoverable user errors.

## 9. Persistence
Application data is stored in `data/applications.json`. The program loads existing records when it starts and saves modifications after data-changing operations.

## 10. Search, Filtering and Sorting
Search supports company, role, location and application ID. Filtering is available by application stage. Sorting is available by company, role, application date, stage and follow-up date.

## 11. Reporting
The dashboard provides total applications, stage counts, selection rate and interview rate. A detailed text report can also be exported.

## 12. Testing Performed
Automated unit tests cover:
1. Valid application creation.
2. Invalid date handling.
3. Invalid stage handling.
4. Duplicate detection.
5. Search.
6. Updating stage.
7. Deleting an application.
8. Persistence after reopening the manager.

## 13. Challenges Encountered
Potential implementation challenges include maintaining valid records, handling incorrect dates and stages, preventing duplicates, and ensuring data remains available after restarting the application.

## 14. Solutions Implemented
Validation functions centralize input rules. The manager checks for duplicate records before insertion. JSON storage provides simple persistence. Separate modules reduce coupling and make the code easier to understand.

## 15. Important Technical Decisions
JSON was selected instead of an external database because the challenge requires a zero-cost solution and the application has a relatively small local dataset. The Python standard library is sufficient for the selected functionality.

## 16. Limitations
The application is command-line based and does not connect to external job portals or provide automatic notifications.

## 17. Future Scope
The project can be extended with SQLite, a GUI, charts, email/calendar reminders, CSV export and optional authentication.

## 18. Conclusion
The Job Application Tracker demonstrates a complete software-development workflow: understanding the problem, designing a modular solution, implementing functionality, validating inputs, persisting data, testing the system and documenting the implementation.
