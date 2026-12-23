# AI assistance and human oversight

HireFlow's AI features are **interaction designs**, not implemented models. The team reported a goal of reducing manual resume reading while leaving recruiting decisions subject to human review.

## Resume assistance

The application flow includes an optional AI resume-generation concept. Phase 1 requirements describe providing candidate information, generating a draft, inspecting it, revising inputs and optionally using the generated result in an application. The documented prototype does not establish whether those services or export formats were built.

The usability study found that some participants did not understand the toggle. A short explanation before enabling it is the documented improvement.

## Assisted shortlisting

The envisioned flow displays candidate cards with relevance scores and a View Full Profile action. The requirements specify that HR can approve or reject suggestions, including a manual override. Figma match scores are presentation examples; they cannot validate accuracy or fairness.

The AI Configuration screen describes Model Creativity and Confidence Score Threshold controls. These are interface concepts; the original evidence does not establish the scale, underlying model or effective behavior.

## Production safeguards (future acceptance criteria)

- Candidates should be able to review and correct any generated resume before submission.
- Criteria should be explicit, job-relevant and auditable; scores should not stand in for hiring decisions.
- Restrict access to authorized users, protect resumes and avoid exposing unnecessary personal data.
- Validate model performance, accessibility, data handling and unfair outcomes in implementation before real recruitment use.

These safeguards summarize design intent and identify work still needed; they are not claims of legal, ethical or technical compliance.
