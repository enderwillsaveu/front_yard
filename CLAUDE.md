# Yard Zone 1 Plant List — HTML Page

## Project Structure

```
yard/
├── CLAUDE.md
├── index.html          ← build target (currently boilerplate only)
└── assets/
    ├── zone1_plants.csv
    └── images/
        ├── diablo_ninebark.jpg
        ├── royal_purple_smokebush.webp
        ├── russian_sage.jpg
        ├── karl_foerster_feather_reed_grass.webp
        ├── sunjoy_mini_maroon_barberry.jpg
        ├── salvia_nemorosa_caradonna.webp
        ├── blue_oat_grass.jpg
        └── blanket_flower.webp
```

## Task

Read `assets/zone1_plants.csv` and build a complete, self-contained `index.html` plant reference page intended to be shared with a non-technical recipient (a partner reviewing landscaping options).

## CSV Structure

The CSV has these columns: `Plant, Role, Placement, Quantity`

Do not require the user to modify the CSV. Derive the image filename from the `Plant` column at build time:

- Lowercase the plant name
- Replace spaces with underscores
- Strip any special characters
- File type can be determined above

Image path pattern: `assets/images/<snake_cased_plant_name>.<jpg | webp>`

## Page Requirements

### Layout

- Clean, modern card grid layout — one card per plant
- Cards should be responsive (CSS grid, auto-fill, min ~280px per card)
- No external dependencies — pure HTML/CSS/JS, fully self-contained, no CDN links

### Each Plant Card Must Show

- Plant photo (from `assets/images/`) — displayed prominently at top of card
- If image file is missing, show a neutral placeholder with the plant name — do not break layout
- Plant name (large, readable)
- Role
- Placement
- Quantity
- A subtle visual badge or label differentiating the three placement zones: **Back perimeter**, **Turf island flanks / Right side near house**, **Sidewalk run / Corner / Front edge gaps**

### Style

- Neutral, clean aesthetic — not loud, not clinical
- Earthy tones appropriate for a landscaping context (think warm grays, greens, muted terracotta)
- Mobile-friendly
- No Lorem Ipsum, no filler content

### Header

Include a simple page header:

- Title: "Zone 1 — Front Yard Plant Plan"
- Subtitle: "Moses Lake, WA · Zone 7a · Full Sun · Drip Irrigated"

### Footer

Simple footer: "Low maintenance perennials selected for alkaline sandy soil, basalt rock mulch, and drip irrigation."

## Notes

- Write all output to `index.html` — do not create additional files
- CSS goes in a `<style>` block in `<head>`
- No JavaScript frameworks
- Do not add navigation, menus, or multi-page structure — this is a single reference page
