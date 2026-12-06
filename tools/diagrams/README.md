# Diagram sources

Python scripts that generate the draw.io diagrams, PNG previews and ADR files in `docs/architecture/`.

| Script | Output |
|---|---|
| `build_dfd.py` | DFD Level 0 and Level 1 (`.drawio`, `.svg`) |
| `build_hld.py` | High-level design (`.drawio`, `.svg`) |
| `build_adrs.py` | ADR files and index (ADR-001 to ADR-027) |
| `build_v2.py` | Architecture v2: DFD Level 0, Level 1, Level 2 assistant, Level 2 ingestion and HLD runtime |
| `check_traceability.py` | Checks every D, FR, NFR, INF and SR ID appears on an architecture artefact; writes the traceability file |

Run from this folder with Python 3; convert SVG to PNG with `rsvg-convert`. Edit the `.drawio` files directly if you prefer; the scripts are a convenience, not the source of truth.
