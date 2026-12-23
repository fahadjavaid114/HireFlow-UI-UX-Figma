# Requirements and role model

The Phase 1 requirements specification describes a recruitment system for applicants, HR professionals, and administrators. This matrix condenses the original requirements into design-facing scope; it does not assert any backend exists.

| Role | Goal | Original requirement groups | Design coverage reported |
|---|---|---|---|
| Candidate | Search, read and apply for jobs; track progress | FR-06, FR-07, FR-13, FR-14 | Listings, details, application, status dashboard |
| Candidate | Create a tailored resume | FR-08 | AI option on application screen; no dedicated generator screen reported |
| HR | Review applications, rank and shortlist; post jobs | FR-09, FR-10, FR-15 | HR dashboard, Post Job, AI Shortlisting |
| Administrator | Maintain accounts, roles and job postings | FR-03–05, FR-16 | Admin dashboard; detailed account management not in the screen inventory |
| All roles | Register and access appropriate capabilities | FR-01, FR-02 | Login and sign-up with role-specific dashboards |
| HR and candidate | Schedule, confirm, or reschedule interviews | FR-11–13 | Requirements only; no dedicated interview screens listed |

## Quality requirements (targets, not measured)

- Standard user actions within 5 seconds and AI operations within 30 seconds under normal load (NFR-01–02).
- Consistent, qualification-related AI ranking and non-discriminatory design (NFR-03–04).
- Encrypt personal data at rest/in transit and restrict administrator access (NFR-05–06).
- Responsive interface with consistent desktop and mobile experience (NFR-07).
- Comprehensive logs and scalability targets (NFR-08–09).

These requirements define future implementation acceptance criteria. The original Figma concept is mobile-oriented; security, speed, accessibility, and fairness of a production service cannot be determined from the prototype documentation.
