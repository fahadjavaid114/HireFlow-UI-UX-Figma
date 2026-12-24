# HireFlow | UI/UX Design

**Live demo:** [https://www.figma.com/proto/EB7dTdn7R73ZOw5Mvc0ola/Hire-Flow-Project?node-id=0-107&p=f&t=HZfp0PyKA4YU9PGP-0&scaling=scale-down&content-scaling=fixed&page-id=0%3A1&starting-point-node-id=0%3A107](https://www.figma.com/proto/EB7dTdn7R73ZOw5Mvc0ola/Hire-Flow-Project?node-id=0-107&p=f&t=HZfp0PyKA4YU9PGP-0&scaling=scale-down&content-scaling=fixed&page-id=0%3A1&starting-point-node-id=0%3A107)

A mobile recruitment experience designed in Figma by **Fahad Javaid, [Muhammad Sohaib](https://github.com/muhammadsohaib902), and Muhammad Numan Asghar** for Applied Human-Computer Interaction (AHCI). HireFlow explores a unified workflow for job seekers, HR professionals and platform administrators, including human-reviewed AI-assisted candidate shortlisting and resume assistance.

**Original Figma design:** [Hire Flow Project](https://www.figma.com/design/EB7dTdn7R73ZOw5Mvc0ola/Hire-Flow-Project?node-id=0-1&p=f&t=aoTgVoCgFibBXz71-0)

![HireFlow documented color palette](assets/palette.svg)

## Project overview

The original project followed four phases: requirements, low-fidelity wireframes, high-fidelity design and usability testing. The final report describes a twelve-screen Figma prototype with a shared component library, Smart Animate transitions and a blue/navy/amber visual language.

- **Candidate:** discover jobs, review details, apply and track application status.
- **HR:** review recruitment metrics, post positions and evaluate candidate suggestions.
- **Admin:** review platform oversight concepts and AI configuration controls.
- **UX evaluation:** five moderated participants, nine tasks, five resulting redesign recommendations.

The reported study found that login, registration, job browsing and HR metrics were easy to navigate, while AI shortlisting discovery and submission feedback needed improvement. Aggregate task completion was 36/45 (80%); the reported mean simplified SUS score was 76.6/100. These are original prototype-study results, not production performance claims.

## Design assets and documentation

| Artifact | Contents |
|---|---|
| [Role requirements](design/requirements.md) | Intended features, role boundaries and quality targets |
| [User flows](design/user-flows.md) | Candidate, HR and administrator journey diagrams |
| [Screen inventory](design/screen-inventory.md) | All twelve reported high-fidelity screens |
| [Design system](design/design-system.md) | Original brand palette, typography, spacing and component names |
| [Design tokens](design/tokens.json) | Documented color and spacing values |
| [AI interactions](design/ai-interactions.md) | Human oversight and AI concept limitations |
| [Usability study](research/usability-study.md) | Aggregated task results and findings |
| [Redesign backlog](research/recommendations.md) | Five observed problems and recommended improvements |
| [Handoff](design/handoff.md) | Completed design phases, gaps and future work |
| [Provenance](design/provenance.md) | Team contributions, public artifact scope and original design excerpts |

## Local run setup

Clone the repository (or download its ZIP and open the extracted folder):

```sh
git clone https://github.com/fahadjavaid114/HireFlow-UI-UX-Figma.git
cd HireFlow-UI-UX-Figma
```

There is no executable mobile application to install. Open the Figma prototype above in a browser, or inspect the local design documentation and diagrams after cloning. Browse the Markdown and Mermaid flow diagrams directly on GitHub. The SVG palette exhibit is an original documentation schematic based on the reported color values. It is not a Figma screenshot.

For a local check, use Python 3.9+:

```sh
python tests/validate.py
```

The script checks relative links, documented palette values, three selected contrast pairings, twelve-screen inventory, and reported aggregate task arithmetic. It does not contact Figma, verify prototype interactions, or substitute for usability testing.

## Scope

This repository presents a **UI/UX design case study**, not a functioning mobile app. The original design and interactive prototype links were supplied by the project author. Figma rendering and interactions have not been independently verified; the repository does not contain raw design exports. There is no recruitment backend, operational resume-generation or shortlisting model, deployed app, or real user/resume/application data in the repository. The original team reports and participant-level study records remain private.
