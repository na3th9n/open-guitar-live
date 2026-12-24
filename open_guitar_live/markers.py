"""Make the printable ArUco markers: uv run python -m open_guitar_live.markers"""

import argparse
from pathlib import Path

import cv2
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas

DICTIONARY = cv2.aruco.DICT_4X4_50
# id: (where it goes, black square size in mm)
MARKERS = {
    0: ("HEADSTOCK", 35),
    1: ("BODY - ceiling side of neck", 40),
    2: ("BODY - floor side of neck", 40),
}
PAPERS = {"letter": letter, "a4": A4}
CELLS = 6  # 4x4 data bits plus a black border cell on each side


def marker_cells(marker_id: int):
    """The marker as a CELLS x CELLS grid, 0 = black, 255 = white."""
    dictionary = cv2.aruco.getPredefinedDictionary(DICTIONARY)
    return cv2.aruco.generateImageMarker(dictionary, marker_id, CELLS)


def make_pdf(path: Path, paper: str = "a4") -> None:
    width, height = PAPERS[paper]
    page = Canvas(str(path), pagesize=(width, height), invariant=1)
    page.setTitle("Open Guitar Live markers")
    page.setFont("Helvetica-Bold", 14)
    page.drawString(15 * mm, height - 18 * mm, "Open Guitar Live markers - print at 100% (actual size)")
    page.setFont("Helvetica", 10)
    page.drawString(
        15 * mm,
        height - 25 * mm,
        "Cut along the dashed lines. Keep the white edge: the camera needs it.",
    )

    # Two copies of each, so there is a spare.
    top = height - 35 * mm
    for marker_id, (label, size) in MARKERS.items():
        margin = size / CELLS  # one cell of white all round
        box = size + 2 * margin
        for copy in range(2):
            x = (15 + copy * 90) * mm
            y = top - box * mm
            page.setDash(3, 3)
            page.rect(x, y, box * mm, box * mm)
            page.setDash()
            cell = size / CELLS * mm
            for row, values in enumerate(marker_cells(marker_id)):
                for col, value in enumerate(values):
                    if value == 0:
                        page.rect(
                            x + margin * mm + col * cell,
                            y + margin * mm + (CELLS - 1 - row) * cell,
                            cell,
                            cell,
                            stroke=0,
                            fill=1,
                        )
            page.setFont("Helvetica", 8)
            page.drawString(x, y - 4 * mm, f"#{marker_id}  {label}")
        top -= (box + 12) * mm

    # Ruler to confirm the printer did not rescale.
    x, y = 15 * mm, 22 * mm
    page.line(x, y, x + 100 * mm, y)
    for tick in range(0, 101, 10):
        page.line(x + tick * mm, y, x + tick * mm, y + 3 * mm)
    page.setFont("Helvetica", 9)
    page.drawString(x, y - 5 * mm, "This line must measure exactly 100 mm (10 cm).")
    page.save()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paper", choices=PAPERS, default="a4")
    parser.add_argument("--out", type=Path, default=Path("assets/markers.pdf"))
    args = parser.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    make_pdf(args.out, args.paper)
    print(f"Wrote {args.out} ({args.paper})")


if __name__ == "__main__":
    main()
