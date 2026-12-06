# Publishing to GitHub (minimal changes)

1. Create ONE empty repository `campus-event-manager` (no README/licence).
2. From this folder:
   git remote add origin https://github.com/nipu134/campus-event-manager.git
   git push -u origin main
   git push origin --all
3. Create the issues from docs/issues.md (Issues tab, or `gh issue create`).
4. Actions tab: CI runs on every push (Chrome is preinstalled on ubuntu-latest, so the Selenium test runs there).
5. Pull requests: all branches are already merged locally, so GitHub will say "no difference" for them.
   To get real PR evidence, open a PR for the rejected branch and for one NEW small branch of your own:
   - feature/12-sms-channel-shortcut -> main : leave a review comment (text in docs/pull_requests.md), then "Close pull request".
   - make one small branch (for example `docs/14-readme-badge`), open a PR, request a change in review, push the fix, then merge.
6. Screenshots for the report: Issues list, Actions run, branch list, PR with review, `git log --graph`, coverage output.
7. Edit docs/learning_log.md and docs/reflection_essay.md so they reflect YOUR real experience and time spent.
