# CareerPilot AI

CareerPilot AI is an autonomous career assistant platform that discovers jobs, filters them, analyzes them with AI, recommends strong matches, and exposes a simple dashboard for monitoring progress.

## Current backend capabilities
- Job discovery and filtering workflow
- AI-assisted job analysis through the analysis service
- Recommendation ranking for APPLY/MAYBE/SKIP outcomes
- Dashboard summary endpoint for jobs, analyses, recommended roles, companies, and missing skills
- Resume tailoring service for ATS-oriented, role-specific resume output
- Cover-letter generation service for personalized applications
- Application tracking summary for monitoring pending review and progress

## Repository layout

```
careerpilot-ai/
│
├── backend/
├── frontend/
├── agents/
├── database/
├── prompts/
├── storage/
├── logs/
├── README.md
└── .gitignore
```

## Getting started
- Install backend dependencies from the backend requirements file.
- Start the FastAPI app from the backend package.
- Use the jobs dashboard route to inspect the current summary of discovered and analyzed opportunities.

## Next milestones
- Company verification
- Recruiter discovery
- Email personalization
- Auto-apply workflow
- Analytics and final testing
