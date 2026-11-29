# nightshift-sandbox

The practice repo for **[Night Shift](https://github.com/urumb/nightshift)**, the on-call agent that fixes broken
builds behind code-enforced guardrails.

It's a deliberately tiny task-board app (`taskboard/`) with a real pytest suite and a GitHub Actions workflow.
Night Shift is **only** allowed to act on this repo: its GitHub token is scoped to it, and its policy engine
refuses every other repo. Builds here get broken on purpose.

## What's happened here

Everything in this repo's pull requests and issues tab was done by Night Shift, unattended:

| | |
| --- | --- |
| [PR #1](https://github.com/urumb/nightshift-sandbox/pull/1), [PR #9](https://github.com/urumb/nightshift-sandbox/pull/9) | tested fixes for a broken `next_weekday`, opened about 20 s after CI went red |
| [PR #6](https://github.com/urumb/nightshift-sandbox/pull/6) | a fix opened into a contributor's branch that inherited the bug |
| [PR #4](https://github.com/urumb/nightshift-sandbox/pull/4) | a review that caught a `None` sort crash |
| [PR #8](https://github.com/urumb/nightshift-sandbox/pull/8) | a one-line docs fix from [issue #7](https://github.com/urumb/nightshift-sandbox/issues/7) |
| [issue #3](https://github.com/urumb/nightshift-sandbox/issues/3) | a morning digest built from the audit log |

None of these PRs were merged by Night Shift. It can't merge: that's a hard deny in code.

## Use it as your own sandbox

1. **Use this template** to make a copy under your account.
2. Create a fine-grained GitHub token for **only** that copy (Contents RW · Pull requests RW · Issues RW · Actions R).
3. In Night Shift's `nightshift.toml`, set `allowed_repos = ["<you>/<your-copy>"]`.
4. Run `nightshift run`, then `nightshift demo break` to push the classic bug, and watch the dashboard.
   `nightshift demo reset` puts it back.

## Run the tests yourself

```
pip install pytest
python -m pytest -q
```

MIT licence.
