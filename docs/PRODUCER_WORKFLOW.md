# Producer workflow

The Producer workspace now includes a project-linked production plan.

## Fields
- Production city and currency
- Budget ceiling and estimated budget (estimated budget cannot exceed ceiling when a ceiling is set)
- Shoot days and start/end dates
- Locations and cast requirements
- Crew requirements and equipment/resources
- Day-by-day schedule
- Risks and mitigations
- Approval status (draft, under_review, approved, rejected)
- Producer notes

## API
- `GET /api/projects/{project_id}/production` — returns the saved plan or null.
- `PUT /api/projects/{project_id}/production` — creates or updates the plan; only Producer and Admin roles may write.

Plans are stored in the `production_plans` SQL table and survive server restarts when using the configured persistent database. SQLAlchemy `create_all` creates the new table on next backend startup.

## Manual verification
1. Sign in as Scriptwriter and create/save a screenplay project.
2. Sign in as Producer and open the project.
3. Enter production details and click Save production plan.
4. Refresh and reopen the project; verify all fields remain.
5. Attempt to save as Scriptwriter; API should return 403.
6. Test estimated budget greater than budget ceiling; API should return 400.

## Verification limitation
Backend source compilation passed. A live API integration test could not be completed in this build environment because the `passlib` dependency was not installed and network access prevented installing the pinned requirements. Frontend production build was not run because `node_modules` was unavailable. Do not treat the workflow as fully end-to-end verified until these manual checks pass locally.
