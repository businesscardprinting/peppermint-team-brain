# Box CAD kit (first built for PP-2026-1156, Ivano @ evanima, 20 Nov 2026)

Python scripts that turn a box spec into a full rigid-box production package:
- 1:1 PDF + DXF dielines for the board blanks, the wraps and the liners;
- a blind deboss separation;
- laminated EVA insert layers;
- an A3 assembly drawing (1:1 top view + section);
- a raster customer proof (page 1 actual size).

## Use
1. Copy the four .py files into a working dir. Install the dependencies:
   `pip install ezdxf reportlab shapely img2pdf potracer cairosvg --break-system-packages`
2. Edit `geom.py`. Every dimension is a constant at the top: contents, board caliper, clearances, cavity layout and EVA layer stack. Nothing else holds numbers.
3. Vectorize the client logo (see `vec.py` notes in the packaging skill), and write `wordmark.json`.
4. Run `python3 build_seps.py <PKG_DIR>` and then `python3 build_drawing.py <PKG_DIR> <PROOF_DIR>`.
5. Rasterize the proof: `pdftoppm -r 200 -jpeg`, then img2pdf at letter size. Write the README. Zip.

The paths for the Ivano job (wordmark.json, the EVA photo) are hard-coded near the top of the two build scripts. Change them per job.
The scripts are specific to a two-piece set-up box with a laminated EVA insert. Treat them as a template, not a library.
