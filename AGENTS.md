# vans-signals

Keeps a Signal from a calling service, then shows it in Slack.

Read `GLOSSARY.md` before you name a domain concept. Read `docs/adr/` before you change the architecture.

## Tests

Run the tests through `uv`, with the same command as CI: `uv run pytest -q -rs`.

The full local run needs Postgres on port 55432. `tests/conftest.py` uses `postgresql://signals:signals@127.0.0.1:55432/signals` when `TEST_DATABASE_URL` is not set. To start that database, run:

```bash
docker run --rm -d --name vans-signals-test-pg -e POSTGRES_USER=signals -e POSTGRES_PASSWORD=signals -e POSTGRES_DB=signals -p 55432:5432 postgres:16
```

When you finish, stop it with `docker stop vans-signals-test-pg`. Without Postgres, the database tests fail on your machine. Then the `Tests` workflow in CI is the result that counts.

## Agent skills

### Issue tracker

Issues and specs live in Jira, in the default project of your `jira init`, used through the `jira` CLI, with the label `vans-signals`. Code and pull requests stay on GitHub. When you start or finish a ticket, move its status as in **Ticket lifecycle**. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one root `GLOSSARY.md` and `docs/adr/`. See `docs/agents/domain.md`.
