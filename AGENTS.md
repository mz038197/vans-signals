# vans-signals

Keeps a Signal from a calling service, then shows it in Slack.

Read `GLOSSARY.md` before you name a domain concept. Read `docs/adr/` before you change the architecture.

## Tests

Run the tests through `uv`. CI runs all tests with `uv run pytest -q -rs`. To choose the tests for your branch, see **Test levels**.

The database tests need Postgres on port 55432. `tests/conftest.py` uses `postgresql://signals:signals@127.0.0.1:55432/signals` when `TEST_DATABASE_URL` is not set. To start that database, run:

```bash
docker run --rm -d --name vans-signals-test-pg -e POSTGRES_USER=signals -e POSTGRES_PASSWORD=signals -e POSTGRES_DB=signals -p 55432:5432 postgres:16
```

When you finish, stop it with `docker stop vans-signals-test-pg`. For a run without Postgres, see **Test levels**.

## Test levels

Each level runs a different set of tests:

- Ticket branch: run only the test files that the ticket changed or added, for example `uv run pytest -q -rs tests/test_post_signal.py`. If the ticket changed no test file, run the test files for the code that it changed. Do not run all tests on a ticket branch.
- Full tests: they run two times for each change. The first run is on your machine. The second run is in CI when you open the PR.
  - On your machine, run `uv run pytest -q -rs > <scratchpad>/pytest.txt 2>&1` one time, on your own branch. Then read the file. Do not run the tests again only to see the result.
  - A small-fix branch: the run on your machine is the last test run of `implement`.
  - A feature: do the run on your machine before you push `feature/<feature>` for its PR into `master`.
  - Pull request: the `Tests` workflow (`.github/workflows/tests.yml`) is the run in CI and the last check. It has Postgres. It fails when pytest skips a test.
  - After the merge, do not run the full tests again on `master`. The push to `master` runs `Tests` again. `Fly Deploy` deploys only a commit that passed `Tests`.

A database test uses the `database_url` fixture, directly or through `client`. Each test in `tests/test_post_signal.py` is a database test. Other tests run without Postgres, for example the tests in `tests/test_slack_webhook.py`. When the run has a database test and Postgres is not available, pytest stops before the first test. Write in your report that pytest stopped because Postgres was not available. Then the `Tests` workflow is the only run.

## Agent skills

### Issue tracker

Issues and specs live in Jira, in the default project of your `jira init`, used through the `jira` CLI, with the label `vans-signals`. Code and pull requests stay on GitHub. When you start or finish a ticket, move its status as in **Ticket lifecycle**. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one root `GLOSSARY.md` and `docs/adr/`. See `docs/agents/domain.md`.
