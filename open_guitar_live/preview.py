"""Live camera view showing which markers are seen: uv run python -m open_guitar_live.preview"""

import argparse

import cv2
import numpy as np

from open_guitar_live.detect import find_markers
from open_guitar_live.markers import MARKERS


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--camera", type=int, default=0, help="camera number from the check script")
    args = parser.parse_args()
    capture = cv2.VideoCapture(args.camera)
    if not capture.isOpened():
        raise SystemExit("Could not open the camera. See docs/phase-0.md, 'Camera permission'.")
    print("Press q in the video window to quit.")
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                raise SystemExit("The camera stopped sending frames.")
            found = find_markers(frame)
            if found:
                ids = sorted(found)
                cv2.aruco.drawDetectedMarkers(
                    frame,
                    [found[i][None] for i in ids],
                    np.array(ids, dtype=np.int32).reshape(-1, 1),
                )
            missing = [f"#{i}" for i in MARKERS if i not in found]
            text = "All 3 markers seen" if not missing else "Missing " + " ".join(missing)
            colour = (0, 200, 0) if not missing else (0, 0, 255)
            cv2.putText(frame, text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, colour, 2)
            cv2.imshow("Open Guitar Live - markers", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        capture.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
