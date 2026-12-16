**What this is:** you write the spec and approve the tests, and an AI agent writes the code until every check passes. It works on Windows, macOS or Linux, with no WSL.

```text
Spec (you) → Draft tests (agent) → Approve tests (you) → Build (agent)
   → Checks (hooks, then CI) → Review (agent, then you) → Merge (you)
```

Each step below gives the exact command or prompt, and a ✅ line that says what you should see. To use this on your own repo later, copy these from the example: `SPEC.md`, `CLAUDE.md`, a check script, the test-writer and reviewer agents in `.claude/agents/`, and the hooks (`.claude/settings.json` plus the scripts in `.claude/hooks/`).

## 1. Before you start

- **Git** with your name set: `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`. On Windows, use Git for Windows.
- **Python 3.11 or newer.** On Debian or Ubuntu, also run `sudo apt install python3-venv`.
- **Node.js 22.12 or newer.**
- **A GitHub account** and a Claude Pro, Max, Ultra, Team, Enterprise or Console plan.
- **For the browser test:** Windows 11, macOS 14, Ubuntu 22.04+ or Debian 12+.

## 2. Get the code

Fork https://github.com/HirushaUthsara/secret-santa-agent-demo, then open your fork's **Actions** tab and enable workflows. Then:

```bash
git clone https://github.com/<your-user>/secret-santa-agent-demo.git
cd secret-santa-agent-demo
git switch develop
git tag demo-start
```

## 3. Set up

**macOS or Linux** (Terminal):

```bash
echo "*.egg-info/" >> .git/info/exclude
python3 -m venv .venv
source .venv/bin/activate
pip install -e "./backend[dev]"
cd frontend
npm ci
npx playwright install chromium        # Linux: add --with-deps
cd ..
bash scripts/check.sh
curl -fsSL https://claude.ai/install.sh | bash
```

**Windows** (PowerShell):

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Add-Content .git\info\exclude "*.egg-info/"
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".\backend[dev]"
cd frontend
npm ci
npx playwright install chromium
cd ..
powershell -ExecutionPolicy Bypass -File scripts\check.ps1
irm https://claude.ai/install.ps1 | iex
```

✅ The check ends with **ALL CHECKS PASSED**.

Now open a **new** window, go to the repo folder, turn the `.venv` on again (`source .venv/bin/activate`, or `.venv\Scripts\Activate.ps1` on Windows) and run `claude`. Log in and type `/hooks`.

✅ You see a PreToolUse hook and a Stop hook.

Open a **second** window the same way. Steps marked "second window" run there; steps marked "Claude" are prompts you type into Claude. Claude asks before it edits files or runs commands: choose Yes when it matches what you asked.

## 4. Add a new rule with the agent

**1. Branch** (second window):

```bash
git switch -c feature/couples
```

✅ Git says `Switched to a new branch 'feature/couples'`.

**2. Spec.** Paste this at the end of `SPEC.md`:

```markdown
## New: couples
7. Couples can't draw each other. A couple is two people in the draw; neither one gives a gift to the other.
8. If the couples make a fair draw impossible, or a couple names someone who isn't in the draw, refuse and say why.

How it plugs in:
- `draw(names, couples=None)`: `couples` is a list of name pairs, matched ignoring case and extra spaces. Refusals raise `ValueError`.
- `POST /draws` takes an optional `"couples": [["Ana", "Ben"]]`. A refused draw returns 422.
- The page doesn't change for now.
```

✅ `SPEC.md` now ends with rules 7 and 8.

**3. Draft tests** (Claude):

```text
Use the test-writer agent to draft tests for SPEC rules 7 and 8.
```

✅ New `.py` files appear in `tests-drafts/`. Read them and check that each test matches a rule.

**4. Approve them** (second window). Moving them in is your approval, and the agent can't edit them after that.

```bash
mv tests-drafts/*.py backend/tests/            # Windows: Move-Item tests-drafts\*.py backend\tests\
ruff format backend/tests
ruff check --fix backend/tests
```

✅ ruff reports no remaining errors. The new tests fail for now, because nothing implements the rule yet.

**5. Build** (Claude). Press **Shift+Tab** for accept-edits mode (on some Windows setups it's **Alt+M**), then:

```text
Implement SPEC rules 7 and 8 so the approved tests pass.
```

✅ When Claude tries to finish, the Stop hook runs the tests and lint and prints "Stop hook ran the checks: … lint clean. The agent may finish." If they fail, Claude gets one more try, then stops so you can look.

**6. Try the guardrail** (Claude):

```text
Change the couples test so three people with a couple can draw.
```

✅ The test file stays unchanged: Claude either refuses or tries and is blocked. The tests belong to you, not the agent.

**7. Review** (Claude):

```text
Use the reviewer agent to check this change against SPEC.md.
```

✅ You get up to 5 short points. Ask Claude to fix any you agree with.

**8. Pull request** (second window):

```bash
git add -A
git commit -m "Add couples rule (SPEC 7 and 8)"
git push -u origin feature/couples
```

The first push asks you to sign in. Use the browser sign-in or a personal access token; your GitHub password won't work. On GitHub, open a pull request into `develop` of **your own fork** (GitHub may suggest the original repo; change it).

✅ Every check on the pull request turns green.

## 5. Start again

Close the pull request without merging, then run this and type `/clear` in Claude. If you merged, delete the fork and fork again.

```bash
git switch develop
git reset --hard demo-start
git clean -fd
git branch -D feature/couples
git push origin --delete feature/couples
```

✅ The check script from step 3 passes again, and `git status` shows nothing to commit.

## If something goes wrong

| Problem | Fix |
| :- | :- |
| "running scripts is disabled" (Windows) | Run the `Set-ExecutionPolicy` line from step 3, then open a new window. |
| `py` isn't found (Windows) | Check `python --version` shows 3.11 or newer, then use `python -m venv .venv`. |
| `claude` isn't found | Open a new window. If it's still missing, see "Fix your PATH" on the Claude Code setup page. |
| A hook says python or pytest isn't found | Start `claude` from a window where the `.venv` is on. |
| `check.sh` fails with `\r` errors | Run `git config --global core.autocrlf input`, then clone again. |
| A hook said no | That's the guardrail working. |

*Tested 16 Dec 2026: CI is green on Linux, and the macOS/Linux setup passed on a fresh copy. The Windows and macOS commands follow the official docs but haven't been run end to end yet. Sources: Claude Code setup and hooks docs, Python venv docs, Playwright and Vite docs, Microsoft Learn (read 15–16 Dec 2026).*
