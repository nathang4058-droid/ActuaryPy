# Publish ActuaryPy on GitHub

Review the package, license, and authorship information before sharing it. The project has not been published to GitHub or PyPI by this delivery.

## Option A: GitHub website (no Git command line required)

1. Extract the ZIP. Open GitHub and sign in to your own account.
2. Create a repository named ActuaryPy (or another available name). Choose Public; do not initialize with a README, license, or .gitignore since those files already exist.
3. Upload all files and directories **inside** the ActuaryPy folder, maintaining their structure. Include hidden .github and .gitignore entries; use the Git approach below if the browser upload omits hidden entries.
4. Commit the files with a meaningful message such as "Initial actuarial toolkit release".
5. Open the Actions tab and check that the tests pass. Review the rendered README and the MIT license.

## Option B: Git command line (recommended)

In PowerShell or a terminal, navigate to the extracted ActuaryPy folder. Create an empty public repository on GitHub as described above, then replace YOUR-USERNAME in the following:

```bash
git init
git add .
git status
git commit -m "Initial actuarial toolkit release"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/ActuaryPy.git
git push -u origin main
```

If Git requests identity, configure your own name and email with git config. If authentication is required, use GitHub's supported authentication workflow. Do not put tokens or passwords into files or commands shared with others.

## After publishing

- Add a description: "Transparent Python tools for actuarial loss modeling, reserving and financial mathematics."
- Suggested topics: actuarial-science, insurance, risk-modeling, monte-carlo, python, statistics.
- Verify the repository installs from a clean checkout and add a v0.1.0 release once testing is green.
- Share it with your actuarial association or classmates for feedback if appropriate.
- Keep a real record of issues, contributions, improvements and user feedback. Do not buy stars, manufacture contributors or claim unverified usage.
- Confirm the distribution name is available before attempting publication to PyPI; a repository name does not establish package-name ownership.

## Claude for Open Source application

If you apply, use your real GitHub identity and repository URL. Describe this as a new, early-stage project and state which implemented features it has, which are planned, and what real feedback or usage exists. A public repository alone does not establish eligibility, and acceptance is not guaranteed. Verify the program's current criteria before applying.

Suggested project description (adapt only if accurate after publication):

"ActuaryPy is an early-stage MIT-licensed Python toolkit for actuarial students and analysts. It implements compound loss simulations, risk measures, basic financial mathematics and deterministic loss reserving, with reproducible synthetic examples and automated tests. I plan to improve distribution fitting, policy modeling and reserving methods based on actual user feedback."

Suggested subscription use:

"I would use Claude Code to improve test coverage, review mathematical implementations, develop additional actuarial models, and maintain clear documentation and examples."
