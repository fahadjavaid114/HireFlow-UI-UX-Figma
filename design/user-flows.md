# User journeys

The final report describes three principal flows. These diagrams are schematic reconstructions based on the written project evidence. Arrows clarify conceptual navigation, not verified exact Figma interaction links.

## Candidate

```mermaid
flowchart LR
    Login["Login / Sign Up"] --> Candidate["Candidate Dashboard"]
    Candidate --> Listings["Job Listings"]
    Listings --> Details["Job Details"]
    Details --> Apply["Apply Job"]
    Apply --> Status["My Applications"]
    Candidate --> Status
    Apply -. "Optional resume assistance" .-> Apply
```

The candidate browses job cards and filters, reads details, then selects a role and applies. Application status is visible through the tracker. AI-assisted resume creation is an intended option on the application form.

## HR

```mermaid
flowchart LR
    Login["Login"] --> HR["HR Dashboard"]
    HR --> Post["Post Job"]
    HR --> Shortlist["AI Shortlisting"]
    Shortlist --> Review["Human profile review"]
    Review --> Decision["Approve / reject recommendation"]
```

The emphasis is visibility of job and application metrics and a human-reviewed shortlist. The review/decision nodes represent actions described in requirements, not additional reported screens.

## Administrator

```mermaid
flowchart LR
    Login["Login"] --> Admin["Admin Dashboard"]
    Admin --> Config["AI Configuration"]
    Admin -. "Requirement" .-> Users["User / role management"]
    Admin -. "Requirement" .-> Monitor["Platform oversight"]
```

The admin concept covers account oversight and model configuration. User management and oversight are requirement-level actions rather than extra Figma screens beyond the reported twelve.
