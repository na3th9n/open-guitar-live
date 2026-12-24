# Open Guitar Live: spec

## Vision

A desktop app inspired by GPT-Live that uses a laptop webcam and mic to coach guitar by voice.
Version 1.0 is a demo to post for others to download.

## Player and setup

Beginner, right-handed, steel-string acoustic. MacBook mic and speakers, no headset. A4 paper.

## Architecture

- Local Python backend: camera, mic, OpenCV/MediaPipe, audio checks, voice and Claude Agent
  SDK calls. ArUco markers locate the neck; fret n is at scale_length * (1 - 2^(-n/12)).
- React frontend talking to it over a localhost websocket.
- Develop in a browser tab first, then wrap in Electron.
- Python owns the camera and mic. It streams clean video, plus fret, string and fingertip
  positions as separate data.
- The headstock sits at a different angle from the fretboard, so markers alone cannot place
  the frets: calibrate once by clicking the nut and 12th fret on a frame.
- During development Claude runs on the subscription login, and the app warns if
  `ANTHROPIC_API_KEY` is set.

## UI

- Tmux-style panes that move and resize with smooth animations. The webcam is the main pane.
- A toggle shows or hides tracking lines, drawn on a canvas over the video.
- A Siri-style swirling blob at the bottom of the webcam pane, no mascot, driven by the real
  voice audio level, with listening, thinking and talking states.
- Panes appear only when needed. Sheet music slides in across the top and the webcam shrinks
  below it. A chord diagram slides in on the right.

## Features (all in 1.0)

- Ask by voice to learn a chord or song.
- Three ways to choose a song: play it from a phone and have the app identify it, drop in a
  sheet music PDF, or ask Claude to search for the chords or sheet music.
- Ask follow-ups, such as the easiest chords for that song.
- Show chord diagrams and sheet music on screen.

## Coaching

- Check tuning before a lesson.
- Audio decides whether the player is right; the camera suggests why.
- Single notes use pitch detection (such as librosa.pyin). For chords, pluck one string at a
  time. Check rhythm when the tempo is known. Buzz detection can wait.
- If detection is uncertain, say so instead of correcting.
- At lesson start, Claude (Sonnet or Opus) writes a line for each likely mistake. Lines are
  pre-rendered and triggered by local rules.
- Live questions go to Claude Haiku
  (`claude-haiku-5-5`); lesson planning used `claude-sonnet-5-6` in the first brief. Questions about hand position include a still frame.

## Voice

- Claude is the brain. faster-whisper for speech to text. Kokoro for the voice, swappable with
  Piper if too slow. Python sends the audio to the page to play.
- Look at Pipecat before building voice plumbing. openWakeWord and Silero VAD otherwise.
- Stream replies sentence by sentence.
- Detect playing, and hold comments until it stops.
- While playing, only a wake word gets a response. Otherwise just talk.
- Later in 1.0: interruption.

## Plan

Stop after each step so it can be tested.

0. Computer check and markers (built; needs a test with the guitar).
1. Python websocket server and a React tab: clean video, markers, calibration, fret, string
   and fingertip data, tracking toggle.
2. Tuner, then note and chord checking with a logged accuracy test (C, G, Em; about 20 right
   and 20 wrong each; camera only, audio only, combined). If poor, fix before going on.
3. Claude coaching in text, chord diagram pane.
4. Voice out, the blob, then voice in with wake word and playing detection.
5. Songs: PDF first, then search, then identification. Sheet music pane and rhythm.
6. Interruption, Electron, packaging and a first-run setup for downloaders.

## Open conflicts and risks

1. **Claude login and distribution.** Anthropic does not allow third-party apps to offer
   claude.ai login or subscription limits without approval
   ([Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview)). Downloaders
   need their own API key. The subscription is fine for personal development only, and the
   computer check's API key warning must change for the download build.
2. **Search versus "no tools".** The first brief wanted one session with no tools. Searching
   for chords needs a second session with web search only.
3. **Interruption with speakers.** Python records the mic but the page plays the voice, so
   nothing removes the app's own voice from the mic. Until solved, pause listening while
   speaking, or require headphones to interrupt.
4. **Current preview** is an OpenCV window that draws on the frame. The web app replaces it;
   marker detection is reused.
5. **Song identification** from a mic needs a recognition service, which means a key, a cost
   or an unofficial library.
6. **Copyright.** A public app should not fetch and redistribute sheet music.
7. **Licences.** The repo has no LICENSE. openWakeWord's ready-made models are non-commercial
   and current Piper is GPL; check both before release.
8. **Downloads.** macOS signing and notarisation need a paid Apple developer account. Printing
   markers and calibrating are extra setup for new users.
