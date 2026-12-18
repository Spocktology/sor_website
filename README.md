# Spaced Out Radio website mockup

A design mockup for spacedoutradio.com. It is not the live site: the email form sends nothing, and the schedule preview is fixed to the week of December 14, 2026.

- `index.html`: homepage
- `episode.html`: sample episode page (Tom King, the Phoenix Lights)

Open either file in a browser. Each one is self-contained, with images and fonts embedded.

The bar at the bottom is for reviewers. It previews the page before a show, on air and with no guests posted, and **Design notes** explains each section.

## Editing

Don't edit the HTML files directly. Change the files in `src/`, then rebuild (Python 3, no packages needed):

```
python src/build.py .
```

- `src/build.py`: page content and layout
- `src/site.css`: styles
- `src/site.js`: schedule, time zones, replays and filters
- `src/assets/`: images and fonts

Show times are stored in UTC in `src/site.js` and converted to each visitor's time zone.

## Still to confirm

- Airtimes for every station except Sauga 960
- Space Travelers Club benefits (proposals, not current perks) and the $5 price
- Episode page timestamps, topic list and case text (drafts)

Photos, logos, artwork and station logos belong to their respective owners.
