# Campaigns refactor progress

Progress log for `docs/campaigns-refactor-plan.md`. On resuming, start from the latest entry below.

## Preparation (complete)

- **Done:** Read the plan and explored the repo: config (`hugo.yaml`, `menus.yaml`, `related.yaml`), all 33 posts' front matter, category/tag term files, layouts (`categories/*`, `home.html`, component partials, `seo/resolve.html`, `sitemap.xml`), `scripts/check_seo.py`, `scripts/test_seo.py`, `.pages.yml`, `archetypes/default.md`, `.github/workflows/deploy.yml`. Captured a clean pre-change production build (Hugo 0.152.2 extended, `hugo --environment production --minify`): 154 output paths saved at `/private/var/folders/gj/y03j56c50ns9zb74lfpjl4h00000gn/T/opencode/campaigns-refactor-baseline/` (`public/` plus `paths.txt`) for the step 5 path comparison.
- **Verified:** Baseline contains the 10 published numbered episodes at dated paths plus the three campaign category pages and their `index.xml` feeds. `GetTerms` preserves front-matter order (scratch probe with two categories), so image directories stay stable when a second category is added. The site currently uses no aliases anywhere. Only three internal links target moved paths: `content/posts/rules-and-hacks/monster-random-tactics.md` (`/categories/twelve-duchies/`), `content/posts/twelve-duchies/s01e05.md` (`/2026/07/s01e04/`), `content/posts/twelve-duchies/s01e07.md` (`/2026/08/s01e06/`). Working tree is clean on branch `docs/campaigns-refactor-plan` with `docs/` untracked.
- **Decisions:**
  - User confirmed: episode titles become `E00 - Introduction` (drop only the `S01` prefix); the Mountaintop Isolation first look gets the **Rules and Tools** broad category.
  - Feed fallbacks (old `/categories/<slug>/index.xml`) will be published by a small script (e.g. `scripts/publish_feed_fallbacks.py`) run from the deploy workflow after the Hugo build, copying each `/campaigns/<slug>/index.xml` to the old path; Hugo aliases handle only HTML.
  - RSS item `guid` for moved episodes will come from the post's first alias (old absolute URL), via a custom `layouts/_default/rss.xml` based on Hugo's internal template.
  - Display category on homepage/cards/headers will prefer the broad categories (`actual-plays`, `rules-and-tools`, `worldbuilding`), else the first category.
  - `post-image.html` will resolve image directories from campaign terms first, then category terms (specific filename then generic per directory), preserving all current banners/thumbnails.
  - The two Forbidden Lankhmar shortcode preview drafts (`dice-preview.md`, `statblock-preview.md`) are left with `categories: []` and no campaign: they are test scaffolding, not campaign material.
- **Next:** Step 2. First action: add the `aliases` entry to `content/campaigns/twelve-duchies/_index.md`, then rework the episode front matter (`slug`, `url`, `campaign_order`, titles). No blockers.

## 1. Register Campaigns and reclassify posts

Complete.

- **Done:** Added the explicit `taxonomies` block (`campaign`/`categories`/`tags`) to `config/_default/hugo.yaml`. Created `content/campaigns/_index.md` (title, description, html+rss outputs). `git mv`-ed the three campaign term files to `content/campaigns/{twelve-duchies,forbidden-lankhmar,mountaintop-isolation}/_index.md` unchanged. Created `content/categories/actual-plays/_index.md` and `content/categories/worldbuilding/_index.md`. Reclassified 27 posts: 24 campaign posts (9 Twelve Duchies episodes, 6 companions, 2 Forbidden Lankhmar episodes, 6 journals + first look) now carry `campaigns: [<slug>]` plus one broad category (Actual Plays for episodes/journals/the-discovery, Rules and Tools for tables/house rules/adventure lists/first look, Worldbuilding for deities/factions); Streetwise posts gained Rules and Tools and The Library Between Worlds post gained Worldbuilding, retaining their original first category for stable image lookups. Tags untouched. Updated `archetypes/default.md` (`campaigns: []`, commented `campaign_order`) and `.pages.yml` (posts `campaigns` list + optional `campaign_order` number field, campaign term entries for the moved files, entries for the two new categories).
- **Verified:** Clean production build passes `scripts/check_seo.py` (57 pages, 147 images, 55 sitemap URLs); both duplicate-title warnings pre-exist in the baseline. Path diff vs baseline shows only campaign/category archive pages changed; every article URL unchanged. `/campaigns/` lists the three campaigns, `/campaigns/twelve-duchies/` lists all 15 campaign posts with feeds at `index.xml`, `/categories/` shows the 5 remaining categories, sitemap gains `/campaigns/*` and the new category pages. `python3 scripts/test_seo.py` passes 9/9 (fixtures still pin the old category inside isolated test builds; aligned in step 5). Known intermediate state, resolved in step 3: campaign post banners/thumbnails are currently unresolved (category slug changed before `post-image.html` learns about campaigns), so their WebP variants are absent from the build. Old `/categories/<slug>/` campaign pages now 404 until step 2 aliases. Environment note: Homebrew `python3` (3.14) has a broken pyexpat; use `/usr/bin/python3` for the scripts.
- **Next:** Step 2. First action: add `aliases: [/categories/twelve-duchies/]` etc. to the three campaign term files, then rework the 11 episode files (published and draft) and give journal entries `campaign_order` 1-6.

## 2. Set reading order and move numbered episodes

Complete.

- **Done:** All 11 numbered episodes reworked (Markdown filenames unchanged): titles dropped the `S01` prefix (`E05 - At The North Gate`), `slug` became `eNN`, explicit `url: /campaigns/<campaign>/eNN/`, and numeric `campaign_order` matching the episode number (0-8 Twelve Duchies, 0-1 Forbidden Lankhmar). The draft FL `e01` follows the same conventions with no alias; all 10 published episodes got root-relative `aliases` entries per the plan table. Journal entries one-six received `campaign_order` 1-6 with dated URLs retained; companion posts (including the first look) left without `campaign_order`. Added `aliases: [/categories/<slug>/]` to the three campaign term files in `content/campaigns/`.
- **Verified:** Production build reports exactly 13 aliases; all 13 old paths now serve meta-refresh redirects to the exact canonical targets in the plan table (alias pages are Hugo's minimal redirect: canonical + refresh, no robots tag). New pages exist at `campaigns/twelve-duchies/e00-e08/` and `campaigns/forbidden-lankhmar/e00/`; draft `e01` correctly excluded from production. Path diff vs baseline: article changes are exactly the 10 episodes (old paths remain only as alias pages); journals keep dated URLs. Sitemap gains the 14 campaign URLs, contains no `s01e` paths, and excludes aliases. Campaign term pages and both campaign and posts feeds (30 items) link to the new canonical URLs. Known intermediate states, resolved later: `check_seo.py`/`test_seo.py` now fail, but every error is on the 13 alias pages (empty og:url, no h1/description) plus their two aggregate side effects; `check_seo` learns redirect-page validation in step 5. Feed `guid` still equals the new permalink (Hugo default), so moved posts would look new to feed readers until step 4's guid change. Fixture/alias collision in test builds resolves gracefully (Hugo skips the alias where the fixture term page exists; legacy/noindex tests still pass). WebP delta vs baseline unchanged from step 1 (campaign images pending step 3).
- **Next:** Step 3. First action: create `layouts/campaigns/list.html` and `layouts/campaigns/term.html` for the campaigns landing and reading-order pages, then update `post-image.html`, `seo/resolve.html`, the navigation partial, and the main menu.

## 3. Build campaign listings and navigation

Pending.

## 4. Deliver redirects and preserve feeds

Pending.

## 5. Verify and cut over

Pending.
