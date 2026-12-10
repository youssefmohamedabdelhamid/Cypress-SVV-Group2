# Publishing the repository to GitHub - done

The repository is published at <https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2>.
Both branches were pushed by the team: `main` (correct code) and `demo/defect-quantity-boundary` (injected defect
DEF-001 for the failure demo). The defect branch must never be merged into `main`.

Clone it with:
```powershell
git clone https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2.git Cypress_SVV_Project
```

Pushing later changes (from `C:\Users\asus\Cypress_SVV_Project`, on `main`):
```powershell
git push origin main
```
Git Credential Manager opens a browser sign-in the first time; no token has to be typed. Never force-push.

What is **not** in the repository (by design, see `.gitignore`): `node_modules/`, `MiniShop/target/`,
fresh Cypress output folders, the per-spec videos of runs 1-3 (still on disk in `Testing/Test_Reports/`),
IDE workspace files and Office lock files. No passwords or tokens are stored in the repository; the demo account
belongs to the local in-memory test database.
