# Publishing and running Anchor

The site is live at **https://lu-yx-cie.github.io/anchor-future-you/**, hosted free by GitHub Pages.

## Update the site

1. Edit `src/anchor.html`. (If this folder sits beside a working copy called `anchor-demo.html`, edit that instead: the build copies it in.)
2. Rebuild:
   ```bash
   python3 build.py
   ```
   It should say `waitlist connected`.
3. On GitHub, open the repository, click **Add file → Upload files**, drop in the new `index.html`, and commit. Then open the `src` folder and upload the new `anchor.html` there the same way.

The live site updates within a few minutes.

## Publish a fresh copy

1. Create a **public** repository on GitHub (free Pages sites need a public one).
2. Put both of your own addresses in `site.config`, and run `python3 build.py`.
3. Upload everything in this folder. `index.html` must sit at the top level.
4. Go to **Settings → Pages**. Under "Branch" choose `main` and `/ (root)`, then **Save**.

Netlify and Cloudflare Pages work too: drop the whole folder onto either one.

## The waitlist

Sign-ups go into a private Google Sheet through a small script.

1. Go to **sheets.new** and name the sheet `Anchor waitlist`.
2. Click **Extensions → Apps Script**. Replace what's there with everything in `waitlist-sheet.gs`.
3. Optional: for an email on every sign-up, fill in `NOTIFY_EMAIL` **inside Apps Script only**. This repository is public.
4. Click **Deploy → New deployment**, choose **Web app**, and set:
   - Execute as: **Me**
   - Who has access: **Anyone**
5. Click **Deploy**, then **Authorize access**. Google warns that the app isn't verified, because you wrote it yourself: choose **Advanced → Go to (project name)**.
6. Copy the web app URL (it ends in `/exec`) into `WAITLIST_URL` in `site.config`, and rebuild.

"Anyone" only lets the website send sign-ups in. Nobody can read the sheet unless you share it with them.

After changing the script later, use **Deploy → Manage deployments → Edit → New version**, so the address stays the same.

## Get it on Google

1. In [Search Console](https://search.google.com/search-console), add the site address as a **URL prefix** property.
2. Verify with the **HTML tag** option: paste the tag into `build.py`, just under the `<title>` line, then rebuild and upload.
3. Under **Sitemaps**, submit `sitemap.xml`.
4. Under **URL inspection**, paste the address and click **Request indexing**.

New sites usually take a few days to two weeks to appear.

## Keep private

Never upload sign-ups, passwords, or your notification email.
