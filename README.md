# kokilsehgal.com

Portfolio site for Kokil Sehgal, brand and communication designer. It's a plain static site
(HTML, CSS and a little JavaScript) with no framework and no build step, hosted on Vercel.

## Folder structure

```
public/                    <- everything here is the live website
  index.html               <- home page text, links, SEO tags
  work/<project>/          <- one page per project (generated, don't edit by hand)
  media/                   <- web-size project images and videos (generated, commit it)
  css/styles.css           <- all styling (colours are variables at the top)
  js/main.js               <- folding carton, looping clips, image viewer, contact form
  images/                  <- portraits, website screenshots, carton artwork
  fonts/                   <- Mona Sans (site) and Newsreader + Instrument Sans (client previews)
extracted/                 <- finished artwork the site is built from, NOT in git
scripts/work_content.py    <- the words and file list for every project: edit this
scripts/build_work.py      <- builds media/, work/ and the home page tiles
scripts/build_assets.py    <- rebuilds portraits, icons and og-image.jpg
source/                    <- originals and templates for build_assets.py, not deployed
vercel.json                <- tells Vercel to serve public/, adds cache + security headers
```

## Editing content

- **Home page:** change the text in `public/index.html`. Leave the parts between the
  `<!-- work:... -->` markers alone, the script fills those in.
- **Projects:** edit `scripts/work_content.py`, then run:
  ```
  pip install "Pillow>=11.3" pymupdf      (ffmpeg is also needed, for the GIFs)
  python scripts/build_work.py
  ```
  Images that are already built are skipped, so this takes seconds. The order on the home
  page is `HOME_ROWS` at the bottom of that file.
- **Removing or renaming a project:** also delete its old folder in `public/work/`, and add a
  redirect in `vercel.json` so old links keep working.
- **Results (₹100 crore a year and so on):** in `index.html` (the `proof` list and the Bombae intro)
  and as `"result"` on the email project in `scripts/work_content.py`.
- **Contact details:** the email address is in `index.html`, `js/main.js` and `scripts/build_work.py`.
- **Resume:** the download button serves `public/Kokil-Sehgal-Resume.pdf`. Replace that file, keeping the name.
- **Folding carton:** `python scripts/build_carton.py` rebuilds its five designs from the print PDFs.
- **Portraits, icons, share image:** replace the file in `source/`, then run `python scripts/build_assets.py`.

## Project images

`public/media/` (about 30 MB) is committed and deployed with the site. After running
`build_work.py`, commit any changes in that folder too, or new images won't show up live.

## Client previews

Redesign previews for prospective clients live in `public/preview/`, one
self-contained HTML file per client (the exported file, unchanged):

```
public/preview/dmi.html   →  https://kokilsehgal.com/preview/dmi
```

To add one: export the page as a single HTML file, save it as
`public/preview/<client-name>.html` (lowercase, hyphens, no spaces), then commit and push.
To take one down: delete the file, then commit and push.

If the export is a folder (`index.html` plus `images/`), combine it into one file first:

```
python scripts/build_preview.py <source-folder> <client-name>
```

Every page under `/preview/` is sent with `X-Robots-Tag: noindex` (see `vercel.json`),
so Google won't list these pages. Never add them to `sitemap.xml` or link to them from
the homepage. Anyone with the link can still open it.

## Preview locally

```
python scripts/serve.py
```
Then open http://localhost:8000.

## Deploying to Vercel

1. Push this folder to a GitHub repository.
2. In Vercel: **Add New → Project**, import the repo. Leave Framework Preset as
   **Other**, with no build command; `vercel.json` already points Vercel at `public/`.
3. Add the domain `kokilsehgal.com` under **Settings → Domains**, and set
   `www.kokilsehgal.com` to redirect to it (the canonical URL has no `www`).

Or use the CLI from this folder: `npx vercel` (preview) / `npx vercel --prod`.

## After launch

- Add the site in [Google Search Console](https://search.google.com/search-console)
  and submit `https://kokilsehgal.com/sitemap.xml`.
- Check the share preview with the [LinkedIn Post Inspector](https://www.linkedin.com/post-inspector/).
- When you edit content, update `<lastmod>` in `public/sitemap.xml`.
