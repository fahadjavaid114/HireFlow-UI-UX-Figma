# Selected original design notes

Excerpts from the team’s final HireFlow design report. They describe the intended Figma prototype, not a released application. This public selection omits private identifiers, participant records and links; the original report remains unchanged.

HireFlow is a mobile application designed to streamline the end-to-end hiring process for HR professionals, administrators, and job seekers. The platform enables HRs to post job openings, review candidates, and leverage AI-assisted shortlisting, while candidates can browse listings, apply with AI-generated tailored resumes, and track their application status in real time.

We selected a deep blue (#1D4E9E) and dark navy (#122C5D) as the primary palette, with amber (#F4A42C) as the accent colour.

Inter was selected as the primary typeface for its excellent screen legibility at small sizes, extensive weight range (Regular through Bold), and its widespread use in professional SaaS products. Generous spacing (8pt grid, 24px screen padding) ensures the interface does not feel crowded despite the information density of a recruitment tool.

All 12 screens were built from reusable Figma Main Components stored on a dedicated Components page (HF/Button/Primary, HF/Button/Secondary, HF/Input/Field, HF/Card/JobCard, HF/Nav/TopBar, HF/Nav/BottomBar, HF/Badge/Status, HF/Card/Metric, and more).

The inclusion of AI Configuration and AI Shortlisting screens was a deliberate product decision informed by Phase 1 research: HR professionals in small-to-medium organisations spend a disproportionate amount of time manually reviewing CVs. The AI Configuration screen's slider-based controls (Model Creativity, Confidence Score Threshold) give HR users a sense of agency and transparency over the AI — addressing the common user concern of 'black box' hiring algorithms. The candidate cards on the AI Shortlisting screen display a match score badge and a 'View Full Profile' CTA to keep the human in control of final decisions.

HireFlow serves two distinct user types — HR professionals/admins and job-seeking candidates — within a single application. The Login screen routes users to their respective dashboards based on role. This decision was made to reduce friction for small companies where the same person may switch roles, and to demonstrate end-to-end workflow coverage in the prototype rather than designing only one side of the marketplace.

Screens: Login · Sign Up · HR Dashboard · Admin Dashboard · Post Job · Job Listings · Job Details · Apply Job · My Applications · Candidate Dashboard · AI Configuration · AI Shortlisting

Prototype: Interactive prototype with 12 screens, Smart Animate transitions, and full navigation flow

Design System: HireFlow colour styles (Primary, Secondary, NavBG, Text Dark/Mid/Light, Border, Success) + 12 Main Components
