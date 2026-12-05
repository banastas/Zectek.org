# Zectek.org

**The Solution for eTomorrow.**

The corporate website of Zectek, a revolutionary collection of e-commerce marketplaces. Best viewed with Netscape Navigator 4.0 or Microsoft Internet Explorer 5.0 at 800x600.

## Structure

- `src/template.html` is the shared header, navigation, sidebar and footer
- `src/pages/` holds the body of each page
- `public/` is the finished site (stylesheet, images and generated pages); deploy this folder
- `build.py` assembles the pages into `public/`

## Building

```bash
python3 build.py
```

No dependencies. To preview locally:

```bash
python3 -m http.server 8000 --directory public
```
