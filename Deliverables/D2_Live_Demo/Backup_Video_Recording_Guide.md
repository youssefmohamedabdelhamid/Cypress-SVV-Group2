# Backup demo video - how to record it

**Status:** the narrated backup video has **not** been recorded yet. A screen recording with your voice needs a
person at the computer, so this guide tells you exactly how to record it in about 20 minutes.
What already exists (recorded automatically by Cypress during the real runs, no narration):
- `Testing/Videos/04-cart-bva_DEFECT-branch_quantity10-fails.mp4` - the BVA spec failing on the defect branch
- `Testing/Videos/04-cart-bva_REGRESSION-after-fix_all-pass.mp4` - the same spec passing after the fix
- one video per spec in `Testing/Test_Reports/run4_regression_after_fix/html-report/videos/`

## Option A - Xbox Game Bar (built into Windows 11, no install)
1. Open IntelliJ with the project and arrange the windows as in the live demo script.
2. Press **Win + G**. In the *Capture* widget click the microphone icon so it is **on**.
3. Click the window you want to record (Game Bar records one application window - for switching between
   IntelliJ and Chrome use Option B), then press **Win + Alt + R** to start and again to stop.
4. The file is saved to `C:\Users\<you>\Videos\Captures\`.

## Option B - Clipchamp screen recorder (preinstalled on Windows 11, records the full screen)
1. Start menu > **Clipchamp** > *Create a new video* > *Record & create* > **Screen and camera** (or *Screen*).
2. Choose *Entire screen*, select your microphone, click **Record**. Follow the script below. Click **Stop**.
3. *Save and edit* > trim the start/end > **Export** > 1080p. Save as `MiniShop_Cypress_Demo_Backup.mp4`.

## Option C - OBS Studio (free, <https://obsproject.com>) if you prefer more control
Scene with *Display Capture* + *Audio Input Capture*, output 1080p / 30 fps MP4, *Start Recording*.

## Recording script (about 8 minutes - follow `Live_Demo_Script.md`, steps 2-13)
| Part | Screen | Narration (read slowly) |
|---|---|---|
| 1 | Browser on <http://localhost:8080> | "This is MiniShop, our system under test, a Spring Boot web shop with registration, catalog, cart, a SAVE10 discount and checkout." |
| 2 | IntelliJ, `cypress.config.js`, `commands.js` | "Cypress is configured with a base URL, video, screenshots and an HTML reporter. Custom commands reset the database before every test." |
| 3 | Cypress runner, `04-cart-bva.cy.js` | "Here are the boundary value tests for the cart quantity: 0, 1, 2, 9, 10 and 11. All pass on the correct code." |
| 4 | Click a command in the log | "With time travel we can see the page exactly as it was at each step." |
| 5 | `git checkout demo/defect-quantity-boundary`, `QuantityPolicy.java` | "We inject an off-by-one defect: less-than instead of less-than-or-equal." |
| 6 | Restart app, run the BVA spec | "The test for quantity 10 fails. Cypress shows the expected and actual value and saves a screenshot." |
| 7 | `git checkout main`, restart, full run | "After restoring the correct operator we run all 89 tests as regression." |
| 8 | HTML report | "All 89 pass. The report summarises every spec. That is the full defect workflow with Cypress." |

## After recording
Copy the file to `Deliverables/D2_Live_Demo/` (do not commit it if it is larger than 50 MB - GitHub rejects
files over 100 MB; upload it to the course drive instead and put the link in the README).
