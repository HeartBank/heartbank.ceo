# CLAUDE.md — `heartbank.ceo`

**Deploys to `heartbank.ceo`** — the Office of the CEO of HeartBank® (Miss Aquarius℠ as the named,
autonomous Chief Executive). ⚠️ **A PUBLIC repository**: everything committed here is published,
history included. Nothing private belongs in it — no plans, no figures, no pointers into private notes.

**Stack: a static, multi-page site** — Vite + Tailwind v4, plain HTML, deployed to **GitHub Pages**
by `.github/workflows/pages-deploy.yml`. Rebuilt from scratch on 2026-09-20; until then this domain
was a Lit single-page app on Firebase Hosting, now in the private `HeartBank/heartbank.ceo-firebase`.

## Commands

- `npm run dev` — Vite dev server on port 61283
- `npm run build` — three guards (`prebuild`), then `vite build` → `dist/`
- `npm run preview` — serve `dist/`
- `npm run brand:sync -- --from <path to brand.333.eco>` — re-vendor the brand layer

## ⭐⭐ Why it is static — and why that is a property, not a preference

The site is **the Office and nothing else**: every B-Shops surface (`/find`, opening a shop, the
verify hop) lives on `thank.heartbank.ceo`. With no Firebase project, no router and no service worker,
*"the institution site carries no app machinery"* is not a rule anyone has to remember — **there is
nothing here to add a database call to.** ⛔ Do not add one. A surface that needs data belongs to the
shops app.

## Layout

```
index.html            /         the Office — first built from demo.heartbank.ceo/Main.dc.html; now edited here
office/index.html     /office/     the Office-of-the-CEO essay
franchise/index.html  /franchise/  the franchise arm — B-Tag™, B-Affiliate/B-Member, the pricing CEO
km/…/index.html       /km/, /km/office/, /km/franchise/ — the same pages in Khmer (2026-11-22), OUR DRAFT until a native
                      reader approves it (/khmer-review), made from the English pages run by run: keep the two in step
404.html              any unknown path — GitHub Pages serves it with a real 404 status
partials/             head · header · footer (+ footer-km.html), substituted at BUILD time (vite.config.ts)
src/styles.css        @theme = the site's tokens (this file is their source)
src/brand/            VENDORED from brand.333.eco — never edit in place
static/               copied verbatim: CNAME · robots · sitemap · analytics.js · IndexNow key · sw.js · icons
scripts/              check-brand.mjs (byte-identical estate-wide)
```

⚠️ **The pages sit at the repository root, not under `src/`,** because the estate's shared workflows
find a page's source by that layout (`snapshot.yml` maps `/office` → `office/index.html`) and read
`static/sitemap.xml` without building. ⛔ Those workflow files are **byte-identical across the estate**
— lay the repo out to suit them; never edit them to suit the repo.

⭐⭐ **ONE definition of the site's shape: `NAV` in `vite.config.ts`.** The build inputs and the header
menu are derived from it; `static/sitemap.xml` and `snapshot-urls.txt` (which the workflows read raw,
so they cannot be generated) are **checked against it**, and the build FAILS if either disagrees.
**To add a page:** add it to `NAV` (with `label_km`), create `<dir>/index.html` AND `km/<dir>/index.html`, add both URLs
to both files, and add the file to the `@source` list in `styles.css`. ⭐ **Every page is in both languages** (`LANGS`;
the build fails if a Khmer document is missing): the header's menu and its EN | ខ្មែរ switch, `og:locale` and the hreflang
alternates are generated per language; a Khmer page takes `partials/<name>-km.html` where one exists. ⭐ The Khmer review
(`npm run khmer-strings` · `khmer-capture` · `khmer-apply`) pairs each English page with its Khmer page by shape. ⭐ **To move one, add a `MOVED` row** — the build writes a
forwarding page at the old address (GitHub Pages cannot 301 on its own) and fails if the target is not
a page. ⛔ Never delete a `MOVED` row; `/about/` → `/office/` is the first (2026-09-20).

## The design — this repo is the source, including its numbers

⭐⭐ **Since 2026-11-11 the LIVE SITE is the source; the drawing is a dated record** (founder: *"deprecate all
source drawings everywhere; keeping the demo in sync is unrealistic"*; `/build` Default 18). The site was
first built from `../demo.heartbank.ceo/Main.dc.html`; `tokens:check` and CI's checkout of the demo repo
are gone (the drawing had already drifted, and the check failed every build). Every colour, size, radius
and face reaches the build through `@theme` in `src/styles.css`: change it there. ⛔ **Never style this site with Tailwind's default scale** (`emerald-700`,
`text-4xl`, `rounded-2xl`, `gray-200`) — another design system's numbers produce a page that looks
*nearly* right, which is the hardest failure to see.

- ⭐⭐ **The drawings and the look (2026-12-25).** One place: a shophouse on a morning street, lamp-lit in the dark theme. Upstairs
  the office, its doors open and its chair empty; downstairs the shops, where people hand things to each other.
  - `art/shophouse.py` draws everything → `src/art/*.svg` (put into the pages by the `<!--#art name-->` directive) and
    `static/art/*.svg` (picture files for Terms and Privacy). ⛔ Never edit an SVG: change the generator and run it.
  - `src/house.css` = the hours of the day (variables, light and dark), the page around the drawing, and the motion.
  - ⛔ **The office is empty on purpose, in every drawing**: no person, face, avatar or portrait in it. The people are in the
    street and the shops.
  - The front page's scene moves by itself, so it carries a Pause button (`static/scene.js`); it rests when out of sight, and
    under reduced motion nothing moves and the button is gone. The inner pages' pictures are still.
- `/office/` and `/franchise/` are long reads: a picture, then one column of text at the site's type scale.
- ⭐ Dark mode follows the OS via `@media (prefers-color-scheme: dark)` — there is no toggle and no
  script to stamp a class. In the drawings, dark is the same street after nightfall.
- ⛔ **Tailwind's sources are NAMED in `styles.css`, not detected** — detection honours `.gitignore`
  only inside a git repository, and a build from a fresh copy scanned `node_modules/` (63 kB of
  unused utilities). A new file that carries class names must be added to the `@source` list.

## The brand layer — vendored, guarded

`brand.uses` declares what this repo takes from `brand.333.eco`; `brand.lock` hashes it;
`check-brand.mjs` runs in `prebuild`, so a drifted copy **fails the build** rather than shipping.
⛔ Never `npm install` the brand package here, and never edit `src/brand/`.

- ⭐ **The B-Wordmark is a composition, not an asset.** The header's `<!--#emblem …-->` directive is
  replaced at build time with an inline `<svg>` built from the vendored `emblem.path.txt`, so
  `currentColor` reaches it. ⛔ Never `<img src>`, never a `wordmark.svg`. The mark stands for the B in
  *Bank*, never the H in *Heart*; `.beating` goes on the `<svg>` (chrome only, never beside a
  person's name).
- ⚠️ **Its geometry is measured, not tuned** — `mark.geometry` in `brand.333.eco/data/brand.json`.
  `styles.css` carries the four insets (they differ because the path is not centred) and the one
  number that is this site's: Newsreader's cap height, `.7083em`. ⛔ Never `transform: scale()`.
- ⚠️ `tokens.css` is vendored and deliberately **not imported**: its `--accent` is a different green
  from the artboard's `#15803d`, and the two are unreconciled (`src/brand/README.md`).

## `static/sw.js` is a KILL SWITCH — keep serving it

⛔⛔ **No page on this site registers a service worker, and the build fails if one does.** The file
exists because the Firebase-era app registered a worker at `/sw.js` with scope `/`, and it is still
installed in every browser that opened the old site. When such a browser re-checks the script, it
gets this one, which drops every cache, unregisters itself and reloads the page. ⛔ **Deleting it
strands whoever has not come back yet** — cheap to keep, expensive to remove. ⛔ Line comments only in
that file (a block comment containing its own terminator once broke a sibling's copy).

## Search, previews, analytics

- `robots.txt` allows everything; the sitemap lists `/`, `/office/` and `/franchise/`. `404.html` hides itself from
  search **by named crawler** (`googlebot`, `bingbot`), never a blanket `robots` meta — a link-preview
  crawler can read the blanket form as "do not process" too.
- ⛔ `og:image` must be an **absolute** URL, or previews render without an image and nothing errors.
- `static/analytics.js` — Cloudflare Web Analytics + the estate's first-party `page_view` beacon to
  `thonly.org/api/track`; no-ops on local hosts. Plain script, no Firebase.
- `/about` → 301 `/about/` (GitHub Pages) → the generated forwarding page → `/office/`. The essay's
  franchise sections moved to `/franchise/` the same day.

## Workflows

`pages-deploy.yml` (this repo's) · `snapshot.yml`, `indexnow.yml`, `google-sitemap.yml` (estate-wide,
byte-identical — ⛔ never edit here). The Google leg needs the `GOOGLE_SITEMAP_CREDENTIALS` secret and
skips gracefully without it. **A public repo's Actions minutes are free.**

## Verifying a deploy

⛔ **Do not trust "deployed".** Fetch the live page and grep it for the new copy *and* the old.
⭐ A browser, not `curl`, is the only check for anything involving a service worker.
