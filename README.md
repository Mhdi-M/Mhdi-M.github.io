# S. Mehdi Moosaviun – personal website

A static multi-page website (HTML, CSS and a little JavaScript, no server needed), ready for GitHub Pages.

Pages: Home, About, Research, Projects (with eight project case studies in `projects/`), Experience, Competitions.

## Publishing (it is already online)

The site is live at **https://mhdi-m.github.io**. It is published from the GitHub
repository **Mhdi-M/Mhdi-M.github.io**, branch `main`, folder `/ (root)` (Settings →
Pages → Deploy from a branch). This folder is that repository's working copy.

To publish an update, commit and push from this folder:

```
git add -A
git commit -m "Update site"
git push origin main
```

GitHub Pages rebuilds in a minute or two.

(If you ever recreate it from scratch, the public repo must be named
`Mhdi-M.github.io` under the **Mhdi-M** account to get that address.)

To preview on your computer first, open a terminal in this folder and run `python3 -m http.server`, then open http://localhost:8000.

## Edit it later

- All text lives in `build.py`. Edit it, then run `python3 build.py` to regenerate every page with the same header and footer. `build.py` rewrites all 14 `.html` files, so a later rebuild overwrites hand edits made directly in the `.html` — do one or the other, and prefer `build.py`.
- Links (LinkedIn, GitHub, Scholar, company sites) are at the top of `build.py` in `LINKS`. **TonbSoftware's website is empty**: add it to `'tonb'` and rebuild, and the company name becomes a link everywhere.
- Photos are in `assets/img/`, the AEB video in `assets/video/`. Replace a file with the same name to swap a picture.
- CV: `assets/Mehdi-Moosaviun-CV.pdf`. It lists the references' email addresses; remove them first if they shouldn't be public.
