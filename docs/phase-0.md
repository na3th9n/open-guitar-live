# Phase 0: what to do with the guitar

## Guitar words

```
      headstock        nut                                      body
    ___________         |                               ______________
   | o   o   o |________|______________________________/              \
   |           |  |  |  |  |  |  |  |  |  |  |  |  |  |     ( )      |  | <- bridge
   |_o___o___o_|________|______________________________\              /
                        |<------ neck / fretboard ---->  \____________/
                        nut      1  2  3  ...      12      ( ) = sound hole
```

- **Body:** the big hollow part. The round opening is the **sound hole**.
- **Neck:** the long stick coming out of the body.
- **Headstock:** the flat piece at the far end of the neck, with the knobs (**tuning pegs**).
- **Fretboard:** the flat front face of the neck, where your fingers press.
- **Frets:** the thin metal bars across the fretboard. "3rd fret" means pressing in the gap
  just before the third bar, counting from the headstock.
- **Nut:** the small slotted bar where the headstock meets the fretboard. The strings rest in
  its slots. It is where counting starts.
- **12th fret:** the twelfth bar from the nut. It usually has a double dot near it. It is
  exactly halfway along the string.
- **Bridge:** the piece on the body where the strings end.
- **Scale length:** the vibrating length of a string. Measure nut to 12th fret and double it.
- **Strings:** 6 is the thickest (nearest the ceiling when you play), 1 is the thinnest.

## Which acoustic do you have?

- **Steel-string** (the usual "acoustic"): metal strings, narrower neck, strings held at the
  bridge by small round pins.
- **Classical:** nylon strings (the three thinnest look like clear fishing line), wider neck,
  strings tied on at the bridge, a headstock with two long slots in it.

The app works with either.

## 1. Check the computer

```bash
uv run python -m open_guitar_live.check
```

It saves a picture from each camera in `check-output/`. Open them and note the number of the
laptop camera (the picture facing you, not the phone's).

**Camera permission:** if macOS asks, allow camera and microphone for your terminal. If there
was no prompt: System Settings > Privacy & Security > Camera (and Microphone).

## 2. Print the markers

```bash
open assets/markers.pdf
```

Print at **100% / actual size**, not "fit to page", on plain matte paper. Measure the line at
the bottom with a ruler: it must be 10 cm.

The sheet is A4.

## 3. Stick them on

Use painter's tape or masking tape, which comes off without harming the finish. Tape over
the white edge only, never over the black. Nothing goes on the strings or fretboard.

| Marker | Where |
|---|---|
| #0 | Front of the headstock, in the middle, between the tuning pegs |
| #1 | Front of the body, beside where the neck joins, on the side nearest the ceiling |
| #2 | Front of the body, beside where the neck joins, on the side nearest the floor |

Keep them flat, and away from where your arm and strumming hand cover them. If #0 does not
fit, tell me how wide your headstock is.

## 4. Check the camera sees them

Sit as you would to play, facing the laptop, with the whole neck in view.

```bash
uv run python -m open_guitar_live.preview --camera 0
```

Use the camera number from step 1. You pass when it says **All 3 markers seen** most of the
time while you hold a chord shape. Press `q` to quit.

## 5. Measure the scale length

Nut to 12th fret, in millimetres, then double it. A typical acoustic is about 645 mm.
Tell me the number.
