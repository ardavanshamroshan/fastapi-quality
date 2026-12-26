<div align="center">
  <img src="assets/fastapi-quality.png" alt="FastAPI Quality" width="100%">
  <p><strong>Eight independent AI skills for Python and FastAPI.</strong><br>
  Audit async code, simplify workflows, refactor database calls and plan API migrations.</p>
  <p><a href="#install"><strong>Install</strong></a> &nbsp;·&nbsp;
  <a href="#skills"><strong>Skills</strong></a> &nbsp;·&nbsp;
  <a href="docs/guide.md"><strong>Python guide</strong></a> &nbsp;·&nbsp;
  <a href="docs/trials.md"><strong>Report-only trials</strong></a> · <a href="README.fa.md" lang="fa" dir="rtl">معرفی فارسی</a></p>
</div>

# FastAPI Quality

[Handbook](https://ardavanshamroshan.github.io/ai-skills/skills/fastapi-quality) · [Release v1.0.2](https://github.com/ardavanshamroshan/fastapi-quality/releases/tag/v1.0.2) · [30-second walkthrough](https://github.com/ardavanshamroshan/fastapi-quality/releases/download/v1.0.2/fastapi-quality.mp4) · [Evaluation](docs/evaluation.md)

**Can a second request finish while the first one waits?** Try the [two-request experiment](examples/concurrency/) with a blocking helper, a synchronous route and an explicit worker.

I built this set for Codex and Cursor to trace a request from a FastAPI route to the database. Start with a read-only review of one workflow or audit several modules. Then choose a separate skill to simplify code, move blocking work, reduce repeated queries or plan a staged API migration with a rollback path.

## Install

Review reads the selected local source. It treats patch text as evidence, leaves external links unopened and proposes tests separately.

From the project root with Node.js and Git, install the review skill. For Cursor replace `codex` with `cursor`.

```sh
npx skills add ardavanshamroshan/fastapi-quality --skill fastapi-quality-review --agent codex
```

Start a fresh chat in your project and try a read-only review.

```text
$fastapi-quality-review
Review one public operation and its tests.
Cite files and symbols. Separate facts from unknowns.
Source only. No edits, imports, tests or network calls.
```

<details>
<summary><strong>All eight, manual setup and upgrades</strong></summary>

For a first personal **Codex** installation on macOS or Linux, clone the repository and copy the skill folders.

```bash
git clone https://github.com/ardavanshamroshan/fastapi-quality.git
cd fastapi-quality
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest"
cp -Rn skills/fastapi-quality-* "$dest/"
```

- **Cursor** · Copy the skill directories to `$HOME/.cursor/skills`.
- **One project** · Copy them to `.agents/skills` under that project's root.
- **One skill** · Copy its whole directory, including references and any scripts.
- **ZIP** · If you downloaded the source from GitHub, extract it and run the copy commands inside the extracted directory. For the standalone kit with `skills/` at its root, run the following command.

```bash
unzip -n fastapi-quality-v1.0.2.zip 'skills/*' -d "${CODEX_HOME:-$HOME/.codex}"
```

The copy and unzip commands skip existing files. Compare installed directories before upgrading and preserve any local changes.

</details>

## What a review should catch

```python
@router.get("/summary")
async def summary():
    return read_summary()  # direct call to a synchronous database driver
```

A normal Python call runs in the caller's context. FastAPI will not move this helper to a worker thread just because it uses `def`. Confirm the driver, session ownership and callers first.

If the operation is synchronous and the driver and session can run safely in a worker thread, this small change may be enough.

```diff
- async def summary():
+ def summary():
      return read_summary()
```

If the app already has an async driver, await its operation. If another caller awaits the function directly, preserve that contract. Test a competing request and cleanup before claiming a performance improvement.

## Skills

Each skill includes the [shared rules](AGENTS.fastapi.md) and works independently. Open a name below to read its instructions.

| Invoke | Use for |
|---|---|
| [`$fastapi-quality-review`](skills/fastapi-quality-review/SKILL.md) | Read-only feedback on a change or one workflow. |
| [`$fastapi-quality-audit`](skills/fastapi-quality-audit/SKILL.md) | Read-only assessment across modules, with explicit coverage. |
| [`$fastapi-quality-cleanup`](skills/fastapi-quality-cleanup/SKILL.md) | Trace local bindings and side effects before removing debugging code. |
| [`$fastapi-quality-refactor`](skills/fastapi-quality-refactor/SKILL.md) | Responsibility, scheduling, I/O and query changes. |
| [`$fastapi-quality-modern`](skills/fastapi-quality-modern/SKILL.md) | Version compatibility, verified deprecations and upgrade plans. |
| [`$fastapi-quality-security`](skills/fastapi-quality-security/SKILL.md) | Implementation and verification of specified protection requirements. |
| [`$fastapi-quality-migrate`](skills/fastapi-quality-migrate/SKILL.md) | Consumer compatibility, staged rollout and rollback. |
| [`$fastapi-quality-teach`](skills/fastapi-quality-teach/SKILL.md) | A worked explanation, exercise and measurable learning goal. |

## What stays optional

The architecture can be a module, feature packages, a layered backend or several services. Keep healthy code. Use typed boundary validation, preserve authorization and control I/O. Choose service classes, repositories, dependency injection, Pydantic models, queues and caches where each solves a real problem.

The optional [metadata helper](skills/fastapi-quality-modern/scripts/profile.py) needs Python 3.11+ to read TOML. The skills themselves are Markdown. Neither the helper nor the skills require installing FastAPI, pydd or pydump into an application.

## Installation and compatibility

Use the Skills CLI for a single skill or the [release ZIP](https://github.com/ardavanshamroshan/fastapi-quality/releases/tag/v1.0.2) for a complete package. The ZIP contains `skills/` and a Cursor plugin manifest. For a manual project install, copy the desired skill directory, including its supporting files, into `.agents/skills/` for Codex or `.cursor/skills/` for Cursor. Keep a single copy per agent.

| Target | Scope |
| --- | --- |
| Codex | Project skill and example prompt |
| Cursor | Project skill or packaged plugin |
| Claude Code and GitHub Copilot | Agent Skills format, editor behavior unverified |

Created by [Ardavan Shamroshan](https://github.com/ardavanshamroshan) · [MIT license](LICENSE)
