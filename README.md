# Al Manasik Tours and Travels Website

Static website source and generated build for **Al Manasik Tours and Travels**.

## Project Structure

- `src/` — Static site builder and source assets:
  - `build.py` — Generates the 11 HTML pages and copies `style.css` and `site.js` into `site/`
  - `fetch_photos.py` — Downloads Wikimedia Commons fallback photos listed in `photos.py` into `site/assets/img/`, records attributions in `src/credits.json`, and runs `build.py`
  - `photos.py` — Wikimedia Commons photo filename mapping
  - `style.css` — Site stylesheet
  - `site.js` — Navigation, image fallback, and inquiry form helper script (with `AGENCY` config for verified phone/WhatsApp numbers)
- `site/` — Generated static site output and local media assets (`assets/logo.png`, `assets/logo-small.png`, `assets/img/`)

## Build

From the repository root:

```bash
python src/build.py
```

To fetch missing Wikimedia Commons photos locally and rebuild:

```bash
python src/fetch_photos.py
```
