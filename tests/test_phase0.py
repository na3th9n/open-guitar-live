import cv2
import numpy as np
import pytest

from open_guitar_live.check import api_key_warning, find_mic, level_db
from open_guitar_live.detect import find_markers
from open_guitar_live.markers import MARKERS, make_pdf, marker_cells


def test_every_marker_is_detected_in_a_picture():
    frame = np.full((400, 1000), 255, np.uint8)
    for n, marker_id in enumerate(MARKERS):
        big = cv2.resize(marker_cells(marker_id), (180, 180), interpolation=cv2.INTER_NEAREST)
        x = 60 + n * 300
        frame[100:280, x : x + 180] = big
    assert sorted(find_markers(frame)) == sorted(MARKERS)


def test_blank_picture_has_no_markers():
    assert find_markers(np.full((200, 200), 255, np.uint8)) == {}


@pytest.mark.parametrize("paper", ["letter", "a4"])
def test_pdf_is_written(tmp_path, paper):
    path = tmp_path / "markers.pdf"
    make_pdf(path, paper)
    assert path.read_bytes().startswith(b"%PDF")


def test_api_key_is_warned_about_without_printing_it():
    assert api_key_warning({}) is None
    warning = api_key_warning({"ANTHROPIC_API_KEY": "dummy-value"})
    assert "ANTHROPIC_API_KEY" in warning and "dummy-value" not in warning


def test_mic_is_picked_by_name_not_the_phone():
    devices = [
        {"name": "iPhone Microphone", "max_input_channels": 1},
        {"name": "MacBook Air Speakers", "max_input_channels": 0},
        {"name": "MacBook Air Microphone", "max_input_channels": 1},
    ]
    assert find_mic(devices) == 2


def test_level_of_full_scale_and_silence():
    assert level_db(np.ones(100)) == pytest.approx(0)
    assert level_db(np.zeros(100)) < -150
