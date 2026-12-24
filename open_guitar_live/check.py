"""Phase 0 check of this computer: uv run python -m open_guitar_live.check"""

import json
import os
import platform
import shutil
import subprocess
from pathlib import Path

import cv2
import numpy as np

OUTPUT = Path("check-output")
RATE = 48000
MIC_NAME = "MacBook"


def api_key_warning(env) -> str | None:
    if "ANTHROPIC_API_KEY" not in env:
        return None
    return (
        "ANTHROPIC_API_KEY is set, so Claude would bill that API key instead of your "
        "subscription. Run: unset ANTHROPIC_API_KEY"
    )


def check_claude() -> None:
    warning = api_key_warning(os.environ)
    print(f"WARNING: {warning}" if warning else "OK: ANTHROPIC_API_KEY is not set")
    if not shutil.which("claude"):
        print("PROBLEM: the claude command is not installed")
        return
    result = subprocess.run(
        ["claude", "auth", "status"], check=False, capture_output=True, text=True, timeout=30
    )
    try:
        status = json.loads(result.stdout)
    except json.JSONDecodeError:
        print("PROBLEM: could not read the Claude login. Run: claude auth status")
        return
    if status.get("loggedIn") and status.get("authMethod") == "claude.ai":
        print(f"OK: Claude is logged in with your subscription ({status.get('subscriptionType')})")
    else:
        print("PROBLEM: Claude is not logged in with a subscription. Run: claude auth login")


def check_cameras() -> None:
    OUTPUT.mkdir(exist_ok=True)
    found = 0
    for index in range(3):
        capture = cv2.VideoCapture(index)
        frame = None
        if capture.isOpened():
            # The first frames are often dark while the camera adjusts.
            for _ in range(30):
                ok, latest = capture.read()
                if ok:
                    frame = latest
        capture.release()
        if frame is not None:
            found += 1
            path = OUTPUT / f"camera-{index}.jpg"
            cv2.imwrite(str(path), frame)
            print(
                f"OK: camera {index} works, {frame.shape[1]}x{frame.shape[0]}, picture saved to {path}"
            )
    if not found:
        print("PROBLEM: no camera picture. Allow camera access for your terminal, then rerun.")


def level_db(samples) -> float:
    """Loudness in dB relative to full scale; silence is very negative."""
    rms = float(np.sqrt(np.mean(np.square(samples, dtype=np.float64))))
    return 20 * np.log10(max(rms, 1e-10))


def find_mic(devices) -> int | None:
    for index, device in enumerate(devices):
        if device["max_input_channels"] > 0 and MIC_NAME in device["name"]:
            return index
    return None


def check_mic() -> None:
    import sounddevice as sd  # needs PortAudio, so only loaded here

    index = find_mic(sd.query_devices())
    if index is None:
        print(f"PROBLEM: no microphone with '{MIC_NAME}' in its name")
        return

    def record(seconds):
        audio = sd.rec(int(seconds * RATE), samplerate=RATE, channels=1, device=index)
        sd.wait()
        return audio[:, 0]

    input("Mic test. Stay quiet, then press Enter...")
    room = level_db(record(3))
    input("Press Enter, then pluck one guitar string once...")
    pluck = record(3)
    # Loudest tenth of a second, since a pluck fades quickly.
    step = RATE // 10
    loudest = max(level_db(pluck[i : i + step]) for i in range(0, len(pluck) - step + 1, step))
    gap = loudest - room
    print(f"Room noise {room:.0f} dB, pluck {loudest:.0f} dB, difference {gap:.0f} dB")
    if room < -90:
        print("PROBLEM: the mic is silent. Allow microphone access for your terminal, then rerun.")
    elif gap < 20:
        print("WARNING: the pluck is hard to tell from room noise. Move closer or quiet the room.")
    else:
        print("OK: the mic hears the guitar clearly")


def main() -> None:
    print(
        f"macOS {platform.mac_ver()[0]}, {platform.machine()}, Python {platform.python_version()}"
    )
    check_claude()
    check_cameras()
    check_mic()


if __name__ == "__main__":
    main()
