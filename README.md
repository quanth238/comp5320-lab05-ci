# Lab 05 Tasks API

The Tasks API serves a paginated list of sample tasks for the Chapter 5 code review lab.

## Before class (environment prerequisites)

- Python 3.11, Git, working GitLab project, and an active GitLab runner.
- The instructor must provide a ready-to-use GitLab group/project or template, with CI enabled.
- If branch protection is part of assessment, the instructor must configure it; `.gitlab-ci.yml` alone does not protect merges.

## Setup

```bash
python3.11 -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
ruff check .
ruff format --check .
mypy src/ --strict
pytest -q --cov=src --cov-fail-under=80
bandit -r src/ -ll
```

To run the API locally:

```bash
uvicorn tasks_api.app:app --app-dir src --reload
# browse http://127.0.0.1:8000/docs
```

## Pagination behavior

`GET /tasks` accepts integer query parameters `page` and `size`.
`page` defaults to 1 and must be at least 1.
`size` defaults to 50 and can be any integer from 1 through 100.
Each successful response is a JSON array of tasks with `id`, `title`, and `completed` fields.

| Request | Expected result |
|---|---|
| `GET /tasks` | HTTP 200 with IDs 1–50 |
| `GET /tasks?page=1&size=20` | HTTP 200 with IDs 1–20 |
| `GET /tasks?page=2&size=20` | HTTP 200 with IDs 21–40 |
| `GET /tasks?page=3&size=50` | HTTP 200 with IDs 101–120 |
| `GET /tasks?page=4&size=50` | HTTP 200 with `[]` |
| `GET /tasks?page=0`, `GET /tasks?size=0`, or `GET /tasks?size=101` | HTTP 422 |

## GitHub Actions

The [Lab 05 workflow](.github/workflows/lab05.yml) runs the same three quality gates on pushes to `lab05-pagination`.
The pull request links the starter and final workflow runs.

## GitLab evidence planning

To capture the initial red pipeline, push the unmodified starter to your own feature branch **before fixing code**; the branch pipeline is expected to fail. Then repair the code and CI configuration and push again to capture the green pipeline. Open the unmerged MR after the fixes. GitLab must be configured to run pipelines for branch pushes. Because stages run sequentially, lint failures can prevent test/security jobs from running in the initial pipeline.

To request an AI review without GitLab integration, run `git diff main...HEAD` after committing changes and provide that diff (not only the PR description) to the assistant. Review its findings and independently verify claims against tests/source. Do not share secrets or private credentials.

This individual lab does not allow self-approval; leave the MR unmerged for inspection.

## Reproducible installation for release 1.0

Run commands from this tasks-api directory. requirements-dev.txt loads
requirements-pinned.txt, which contains the exact direct and transitive versions
verified in QA. Keep both files together and commit them to GitLab. CI installs
the same pins and uses the recorded Python 3.11 container image digest.

For Windows, create the environment with `py -3.11 -m venv .venv` and activate
it with `.venv\Scripts\Activate.ps1` in PowerShell. Windows has not been
independently tested. On macOS/Linux, use `python3.11` as above.

For a prepared clone, capture the first red pipeline before repairs:

```bash
git switch -c lab05-pagination
git push -u origin lab05-pagination
```

Then complete your changes and push again. Save pipeline URLs, commit SHAs
and logs; the first failure can stop later CI stages from running. The
instructor must initialize the repository baseline and configure the runner
and target-branch protections before class. Submit an open, unmerged MR.
