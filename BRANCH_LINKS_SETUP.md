# Branch & Live Link Setup (Keeping `main` Untouched)

Target repository: `https://github.com/Plaksha-University/knowledge_map`

This kit keeps the existing **`main`** branch **100% untouched** (zero commits, zero resets, zero force-pushes) while putting both new versions on separate branches with shareable live links.

## 1. Push Both New Branches + Preview Branch

Unzip `plaksha_curriculum_web_deploy_kit.zip` and run:

```bash
chmod +x push_branches_keep_main.sh
./push_branches_keep_main.sh
```

What this creates on GitHub (leaving `main` untouched):
- **`v2.0-full-baseline`** (tag `v2.0.0-pre-usertesting`) — Full 8-tab maintainer baseline build
- **`v2.1-usertesting`** (tag `v2.1.0-usertesting`) — Streamlined user-testing build (`UI_VISIBILITY_CONFIG`)
- **`gh-pages`** — Hosts current `main` at `/` alongside `/v2-0-full/` and `/v2-1-usertesting/`

## 2. Enable Live Links

### Option A — GitHub Pages Only (Recommended, zero extra accounts)
1. Open **GitHub → Settings → Pages** on `Plaksha-University/knowledge_map`.
2. Under **Build and deployment**, set:
   - **Source:** `Deploy from a branch`
   - **Branch:** `gh-pages` and folder `/ (root)`
3. Click **Save**. Within ~1 minute, all three URLs will be live:
   - Current `main` site: `https://plaksha-university.github.io/knowledge_map/`
   - `v2.0-full-baseline`: `https://plaksha-university.github.io/knowledge_map/v2-0-full/`
   - `v2.1-usertesting`: `https://plaksha-university.github.io/knowledge_map/v2-1-usertesting/`

Future pushes to `v2.0-full-baseline` or `v2.1-usertesting` automatically rebuild and update only their own subfolder on `gh-pages` via `.github/workflows/deploy.yml` (`keep_files: true`).

### Option B — Netlify / Vercel (Separate subdomain per branch)
If you prefer true branch-per-URL hosting:
1. Import `Plaksha-University/knowledge_map` into **Netlify** (uses `netlify.toml`) or **Vercel** (uses `vercel.json`).
2. Keep `main` as the production branch (untouched).
3. Enable **Branch Deploys** for `v2.0-full-baseline` and `v2.1-usertesting`. Each push gives you an automatic preview URL (e.g., `https://v2-0-full-baseline--<site>.netlify.app` and `https://v2-1-usertesting--<site>.netlify.app`).
