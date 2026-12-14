# Claudio López-Guerra — personal website

A static website (plain HTML + CSS, no framework) for GitHub Pages.

## Pages
`index.html` (Home), `research.html`, `equal-subjection.html`, `teaching.html`,
`writing.html` (Public Writing), `contact.html`.

## Editing
All text lives in `build.py`. Edit it, then run:

    python3 build.py

and commit the regenerated `.html` files. Styles are in `assets/css/style.css`;
images are in `assets/img/`.

## Publishing on GitHub Pages
Repository **Settings → Pages → Build and deployment → Source: Deploy from a branch**,
branch `main`, folder `/ (root)`.

## Domain
The site is served at https://claudiolopezguerra.com (DNS at Porkbun; four A records to GitHub Pages and a `www` CNAME). The `CNAME` file holds the domain; do not delete it.

## CV
The CV is `assets/docs/Lopez-Guerra_CV.pdf`. To update it, replace that file (same name).

## Discount code
The *Equal Subjection* discount code is set once, as `DISCOUNT_CODE` in `build.py`.

## Photographs
All photographs on this site are © Claudio López-Guerra. All rights reserved.
