# Bonneville School — High School Diploma

A print-ready 11 × 8.5 in (landscape, 300 DPI) diploma for **Omar E. García**, Class of **2002**.

| File | What it is |
|---|---|
| `output/Bonneville_School_Diploma_Omar_E_Garcia_2002.png` | Full-resolution 3300 × 2550 image |
| `output/Bonneville_School_Diploma_Omar_E_Garcia_2002.pdf` | Same, as a print-ready PDF (11 × 8.5 in) |
| `output/preview.jpg` | Small preview |
| `assets/logo_transparent.png` | School crest with the green background removed |

## Regenerate

```bash
pip install pillow numpy scipy
python remove_background.py   # assets/logo_original.webp -> assets/logo_transparent.png
python make_diploma.py        # writes output/
```

Edit the constants at the top of `make_diploma.py` (`RECIPIENT`, `ADDRESS`, `DATE_LINE`,
`SIGNERS` — currently Nilda Rivera (Director) and Raul Ramos (Principal), each with a distinct generated hand via `SIG_STYLES`, …) to change the wording. The signatures are generated, unreadable pen strokes
and are not the signatures of any real person.

Fonts (SIL Open Font License, via Fontsource): UnifrakturMaguntia, Pinyon Script,
EB Garamond, Cinzel.
