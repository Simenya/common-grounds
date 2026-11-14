# Common Ground Solutions Center: website

Static multi-page site (plain HTML and CSS, a little vanilla JS). No framework and no build dependencies beyond Python 3.

Pages: Home, About (mission, vision, 4Rs, leadership), Approach (stakeholders, ten-stage method), Services, Partnership (with Regena Systems Africa), Contact.

## Edit and rebuild

Content and layout templates live in `build.py`; styles in `assets/styles.css`. After editing:

```bash
python3 build.py
```

This rewrites the `*.html` files. Do not edit the generated HTML by hand.

## Run locally

```bash
python3 -m http.server 4180
```

then open http://localhost:4180

## Deploy (GitHub Pages)

`.github/workflows/pages.yml` publishes `*.html` and `assets/` on every push to `main`. In the repo, Settings, Pages, Source must be **GitHub Actions**.

## Relationship to the Regena site

Same facts and wording where the two overlap (partnership, lifecycle, Nakifuuma, Kigali alignment). CGSC is distinguished by a navy and gold palette with serif headlines; Regena is green with Poppins. Regena link: https://simenya.github.io/regena-systems/

## Before launch

- Confirm CGSC's exact legal name and a street or office address (none is shown), and whether to keep the personal Gmail addresses from the deck or move to company mailboxes.
- Confirm Prof. Amadei's bio wording and add a portrait.
- Add a privacy notice if the enquiry form moves beyond `mailto:`.
- Add `sitemap.xml`, `robots.txt` and a share image.
