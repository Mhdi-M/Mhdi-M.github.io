# S. Mehdi Moosaviun – personal website

A static multi-page website (HTML, CSS and a little JavaScript, no server needed), ready for GitHub Pages.

Pages: Home, About, Research, Projects (with four case studies in `projects/`), Experience, Competitions.

## Put it online (about 5 minutes)

1. Sign in to GitHub as **itsSMehdiM**.
2. Create a new **public** repository named exactly `itsSMehdiM.github.io`.
3. Click **uploading an existing file** and drag in everything from this folder (all `.html` files and the `assets`, `css`, `js` and `projects` folders). Click **Commit changes**.
4. Go to **Settings → Pages**, set Source to **Deploy from a branch**, branch **main**, folder **/ (root)**, and Save.
5. After a minute or two the site is live at **https://itssmehdim.github.io**.

To preview on your computer first, open a terminal in this folder and run `python3 -m http.server`, then open http://localhost:8000.

## Edit it later

- All text lives in `build.py`. Edit it, then run `python3 build.py` to regenerate every page with the same header and footer. You can also edit the `.html` files directly.
- Links (LinkedIn, GitHub, Scholar, company sites) are at the top of `build.py` in `LINKS`. **TonbSoftware's website is empty**: add it to `'tonb'` and rebuild, and the company name becomes a link everywhere.
- Photos are in `assets/img/`, the AEB video in `assets/video/`. Replace a file with the same name to swap a picture.
- CV: `assets/Mehdi-Moosaviun-CV.pdf`. It lists the references' email addresses; remove them first if they shouldn't be public.
