# Shivamogga District Dashboard

Responsive dashboard with a light theme, district-to-taluk-to-village map exploration, and five tabs:

- District overview
- Jal Jeevan Mission
- PM-KISAN
- PM Awas Yojana (Urban and Gramin shown separately)
- e-Shram

The Data Checks tab has been removed. Source actions and reporting-date labels remain available alongside each scheme.

The ChatGPT toolbar, Ask composer (including text/chart selection prompts), and in-app Publish action have been removed; the five scheme tabs and map exploration remain available.

## Hosting

The included GitHub Actions workflow installs the pinned dependencies, builds the dashboard from source, verifies the output, and publishes it to GitHub Pages on pushes to `main`.

Expected Pages address after deployment: https://mba25raj-art.github.io/shivamoggadashboard/

If first-time Pages enablement is blocked by repository policy, open **Settings → Pages**, set **Source** to **GitHub Actions**, and rerun the workflow.

For local preview, run `python3 -m http.server 8000 --directory dist`, then open http://localhost:8000. Serve the whole directory; the HTML loads its accompanying JSON snapshot.

## Editing and rebuilding

Dashboard components and responsive styling live in `src/content/dashboard/`; the app-wide light palette is in `src/theme.css`. Reviewed rows and provenance are in `src/data.json`.

The toolbar customization uses the authorized source build. Install the pinned dependencies, then run the Data plugin's canonical source build from an environment with that plugin installed:

```sh
npm ci
node <data-plugin-root>/scripts/data-app.mjs build --project-dir <checkout> --source
python3 scripts/prepare-static-build.py
python3 scripts/verify-static-build.py
```

Push the source changes to trigger the build and deployment. The workflow uses the reviewed government figures in `src/data.json`; it does not download or refresh them. The generated `dist/` files can be rebuilt locally for preview without uploading the large compiled HTML through the GitHub connector.

## Data

Government-source figures retrieved 23 October 2026 are displayed directly, with their reporting dates and source links.

- JJM district, block and village counts use the official JJM reporting data; maps use KGIS geometry.
- PM-KISAN payment records retain their published periods, ending Aug–Nov 2022.
- e-Shram district and taluk registrations display the respective published counts as of 20 November 2025.
- PMAY-Urban housing stages and the PMAY-Gramin waiting-list cohort are displayed separately.

Audit and reconciliation notices have been removed from the dashboard views. Source rows, definitions and provenance remain available through source actions.
