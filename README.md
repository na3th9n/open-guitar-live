# Open Guitar Live

A local Python app that coaches beginner guitar: it will watch your fretting hand through the
laptop camera, listen through the mic, and say what to fix.

**Status: early.** So far it has a computer check, a printable marker sheet and a live preview
that shows whether the camera sees the markers. Chord checking, coaching and voice are not
built yet. See the [spec and plan](docs/spec.md).

## Try it

Needs macOS, [uv](https://docs.astral.sh/uv/), Claude Code signed in, and an acoustic guitar.
Follow [docs/phase-0.md](docs/phase-0.md).

```bash
uv sync
uv run pytest
```
