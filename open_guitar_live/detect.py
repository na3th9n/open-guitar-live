"""Find markers in a camera frame."""

import cv2

from open_guitar_live.markers import DICTIONARY, MARKERS


def find_markers(frame) -> dict:
    """Return {marker id: 4x2 array of corners} for our markers in the frame."""
    detector = cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(DICTIONARY))
    corners, ids, _ = detector.detectMarkers(frame)
    if ids is None:
        return {}
    return {int(i): c[0] for i, c in zip(ids.flatten(), corners) if int(i) in MARKERS}
