# Diagram sources

Python scripts that generate the draw.io diagrams, PNG previews and ADR files in `docs/architecture/`.

| Script | Output |
|---|---|
| `build_dfd.py` | DFD Level 0 and Level 1 (`.drawio`, `.svg`) |
| `build_hld.py` | High-level design (`.drawio`, `.svg`) |
| `build_adrs.py` | ADR files and index |

Run from this folder with Python 3; convert SVG to PNG with `rsvg-convert`. Edit the `.drawio` files directly if you prefer; the scripts are a convenience, not the source of truth.
