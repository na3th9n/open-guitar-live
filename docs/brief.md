# Brief

A local app that coaches me on guitar. I say or type "I want to learn C" (or paste a chord
chart). It watches my fretting hand through the laptop webcam, listens through the mic, and
tells me out loud what is wrong.

## Player and setup

Beginner, right-handed, steel-string acoustic guitar. A4 paper. MacBook mic and speakers, no headset.

## Stack

Python 3.11 with uv. OpenCV ArUco markers to locate the neck; fret positions are
scale_length * (1 - 2^(-n/12)). MediaPipe Hands for fingertips. librosa for checking notes.
claude-agent-sdk on the Claude subscription login, not an API key (warn if ANTHROPIC_API_KEY
is set), one long-running session with no tools: claude-sonnet-5-6 plans lessons,
claude-haiku-5-5 gives live replies. Piper TTS. openWakeWord, Silero VAD, faster-whisper.

## Design rules

- The mic decides whether I am right. The camera only suggests why. Strings are plucked one
  at a time so each can be checked.
- When a lesson starts, Claude writes one short line per likely mistake. They are pre-rendered
  with Piper and played from local rules.
- If detection is uncertain, say so instead of correcting.
- Listening pauses while the app speaks. This matters more with speakers than headphones.

## Phases

0. Check OS, camera, mic and scale length. Printable markers and where to stick them.
1. Camera overlay showing frets, strings and fingertips live.
2. Mic check, plus a test script for C, G and Em: about 20 correct and 20 wrong attempts each,
   logging camera-only, audio-only and combined accuracy. No Claude or voice yet. If accuracy
   is poor, say why and propose a fix before continuing.
3. Claude coaching with text output, then Piper.
4. Wake word and speech input, with a hotkey as backup.

## Decided

The headstock sits at a different angle from the fretboard, so marker positions alone cannot
place the frets. Phase 1 adds a one-time calibration: click the nut and 12th fret on a frame.
