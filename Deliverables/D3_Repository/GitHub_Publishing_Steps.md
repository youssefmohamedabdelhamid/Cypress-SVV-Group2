# Publishing the repository to GitHub (needs your GitHub account)

The repository is complete locally. Pushing it needs your own GitHub login, which only you can do.

1. Sign in at <https://github.com> and click **New repository**.
   - Name: `minishop-cypress-svv` (any name works). Visibility: Public or Private as your instructor requires.
   - **Do not** tick "Add a README", ".gitignore" or "license" (the repository must be empty).
2. Open PowerShell in `C:\Users\asus\Cypress_SVV_Project` and run (replace `<user>`):
   ```powershell
   git remote add origin https://github.com/<user>/minishop-cypress-svv.git
   git push -u origin main
   git push origin demo/defect-quantity-boundary
   ```
   Git for Windows opens a browser window to sign in the first time (Git Credential Manager). No token has to be typed.
3. Refresh the GitHub page: you should see the README, both branches (branch drop-down) and the commit history.
4. Optional: add the team members as collaborators (*Settings > Collaborators*).

What is **not** in the repository (by design, see `.gitignore`): `node_modules/`, `MiniShop/target/`,
fresh Cypress output folders, the per-spec videos of runs 1-3 (still on disk in `Testing/Test_Reports/`),
IDE workspace files and Office lock files. No passwords or tokens are stored in the repository; the demo account
belongs to the local in-memory test database.
