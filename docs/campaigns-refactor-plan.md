# Campaigns refactor plan

Move the three campaign landing pages and the 10 published numbered episodes under `/campaigns/`. Keep all article Markdown under `content/posts/`, retain the dated permalink pattern for other posts, and leave publication dates and draft status unchanged.

## Progress handoff

After completing each numbered step and before starting the next, create or update `docs/campaigns-refactor-progress.md`. Keep one short entry per step with:

- **Done:** What changed, with the key file paths.
- **Verified:** What was checked and the result. Note anything still unverified.
- **Next:** The next step number and the first action to take, plus any blocker or pending decision. If there is no work left, say so.

On resuming, read the progress document and start from its latest entry.

## 1. Register Campaigns and reclassify posts

In `config/_default/hugo.yaml`, explicitly register all three taxonomies:

```yaml
taxonomies:
  campaign: campaigns
  category: categories
  tag: tags
```

- Add `content/campaigns/_index.md`. Move the three campaign term files from `content/categories/<slug>/_index.md` to `content/campaigns/<slug>/_index.md`, keeping their titles, introductions, and metadata.
- Replace the old campaign category on each campaign post with `campaigns: [<campaign-slug>]`. Assign a broad category independently: **Actual Plays** for numbered episodes and journal entries, **Rules and Tools** for house rules, tables, and tools, and **Worldbuilding** for setting and lore. Keep companion posts in their campaign. For example, Twelve Duchies encounter tables are in both Twelve Duchies and Rules and Tools.
- Keep existing tags so their archives and feeds continue to work, including `actual-play` and `world-building`. Add the Streetwise posts to Rules and Tools and The Library Between Worlds post to Worldbuilding. Retain their old category assignments so those archives and feeds still work; show the three broad categories in the main browsing surfaces.
- Update `.pages.yml` and `archetypes/default.md` for campaigns and optional `campaign_order`. Update the Pages CMS entries for the moved campaign term files.

## 2. Set reading order and move numbered episodes

- For numbered episodes, change `slug: s01eNN` to `slug: eNN`, remove the season prefix from the visible title, and set `url: /campaigns/<campaign-slug>/eNN/` explicitly. Keep the Markdown filenames. Give each episode a numeric `campaign_order` matching its episode number; `0` is valid for the introduction.
- Give the Mountaintop Isolation journal entries `campaign_order` values 1 to 6, retaining their dated URLs. Leave `campaign_order` unset on companion posts, including the Mountaintop Isolation first look. Apply the metadata and URL conventions to drafts too, but create redirects only for published URLs.
- Add each old public path in the table below as a root-relative Hugo `aliases` entry on the corresponding destination page.

| Old path | New canonical path |
| --- | --- |
| `/categories/twelve-duchies/` | `/campaigns/twelve-duchies/` |
| `/categories/forbidden-lankhmar/` | `/campaigns/forbidden-lankhmar/` |
| `/categories/mountaintop-isolation/` | `/campaigns/mountaintop-isolation/` |
| `/2026/01/s01e00/` | `/campaigns/twelve-duchies/e00/` |
| `/2026/01/s01e01/` | `/campaigns/twelve-duchies/e01/` |
| `/2026/02/s01e02/` | `/campaigns/twelve-duchies/e02/` |
| `/2026/02/s01e03/` | `/campaigns/twelve-duchies/e03/` |
| `/2026/07/s01e04/` | `/campaigns/twelve-duchies/e04/` |
| `/2026/07/s01e05/` | `/campaigns/twelve-duchies/e05/` |
| `/2026/08/s01e06/` | `/campaigns/twelve-duchies/e06/` |
| `/2026/09/s01e07/` | `/campaigns/twelve-duchies/e07/` |
| `/2026/11/s01e08/` | `/campaigns/twelve-duchies/e08/` |
| `/2026/10/s01e00/` | `/campaigns/forbidden-lankhmar/e00/` |

## 3. Build campaign listings and navigation

- Add Campaigns to the main menu and keep `/categories/`. Show the campaign landing pages on `/campaigns/`.
- On each campaign landing page, show **Read in order** for entries with `campaign_order`, sorted numerically, and **Lore and reference** for the rest. Check for field presence so Episode 00 is included. Link **Start here** to the first published ordered entry.
- Use the same ordered list for previous and next episode or journal links. Keep companion posts out of this sequence, but allow related posts to surface companion material from the same campaign. Preserve existing navigation for posts outside campaigns.
- Update the homepage, post cards, post headers, and internal links to use the new terms and canonical destinations. Update the post image partial and search metadata resolver so the category and slug changes do not break existing banners, thumbnails, or social previews.

## 4. Deliver redirects and preserve feeds

- Deliver `docs/cloudflare-bulk-redirects.csv` ready to upload. Use the same targets as the Hugo aliases for the 13 HTML URLs above. Add three more rows mapping `/categories/<slug>/index.xml` to `/campaigns/<slug>/index.xml` for the three campaigns.
- Follow [Cloudflare's import format](https://developers.cloudflare.com/rules/url-forwarding/bulk-redirects/reference/csv-file-format/): no header row, one `source,target,302,TRUE` entry per line, exact matches. Use `302` (temporary) for the initial rollout. The fourth column, `TRUE`, preserves the request query string for both page and feed redirects. Leave query strings out of the source URLs. Example:

  ```csv
  artifakt.co.uk/2026/01/s01e01/,https://artifakt.co.uk/campaigns/twelve-duchies/e01/,302,TRUE
  ```

- Serve valid RSS feed XML at the three old feed paths on GitHub Pages as a fallback. Publish copies of the corresponding new feeds as part of the build; Hugo HTML aliases are only for the HTML URLs. Keep `/posts/index.xml` at its existing path.
- In feeds containing moved episodes, use the new canonical URL for the item link and retain the old absolute URL as the RSS item identifier (`guid`). This prevents feed readers from treating moved posts as new items.

## 5. Verify and cut over

- Build with the deployment version, Hugo 0.152.2 extended, using `hugo --environment production --minify` and a clean output directory. Compare paths with the pre-change build: the 10 numbered episodes are the only articles whose public URLs should change.
- Update `scripts/check_seo.py` to validate redirect targets separately from full page metadata. Run it against the production output and run `python3 scripts/test_seo.py`. Verify the new canonical tags and sitemap entries, and confirm aliases and feeds are excluded from the sitemap.
- Check the reading order, artwork, and internal links. Verify that every upload row has a live output target, the 13 HTML aliases match their upload rows, and old and new feed paths contain valid XML with the expected stable item identifiers.
- Publish the new pages, aliases, and feed fallbacks first. Verify the fallbacks before enabling the Cloudflare Bulk Redirect Rule. After enabling it, check that each old URL returns a `302` directly to the intended page or feed. Test old page and feed URLs with a query string and confirm it appears on the redirect destination.
