# Strategy — Draw the Cutest Puppy

## The game

An AI judge compares images two at a time and picks the cuter one. The
judge weighs, in order: (1) cuteness at first glance, (2) craft —
composition, colour and detail, (3) originality, (4) fit to the theme.
There is no tie; every game is judged in both orders, and margins matter
(a decisive win scores more than a hairline win).

## Our approach

- **First-glance aww, maximised.** One puppy, face huge in the frame,
  looking straight at the viewer. The classic cute triggers, all at once:
  oversized round glossy eyes with star-sparkle highlights, long floppy
  ears framing the face, a small pink nose, tiny paws tucked together.
- **A head tilt + a tiny pink bow.** The tilt reads as curiosity and
  endearment; the bow is a small distinctive signature that makes the
  image recognisable and less generic than a plain puppy portrait.
- **Warm, soft craft.** Cream-and-golden fur with gentle shading, a warm
  pastel peach background with soft blurred hearts and bokeh — the palette
  supports the theme instead of competing with the puppy.
- **No text.** Cuteness is shown, not explained; the judge's brief says
  explanation for its own sake does not count.

## Iteration

Two drafts were generated and compared head to head. Draft 1 (frontal,
symmetrical) was very cute; draft 2 (head tilt, sparkle eyes, bow) beat
it on cuteness, craft and originality, so draft 2 is the entry. Further
variants were judged unlikely to beat it — verified plateau.

## Determinism

`main.py` is standard-library-only Python and copies the finished
1024×1024 PNG (`puppy.png`, 493,965 bytes) to `/output/entry.png`.
Same bytes every run; verified by running twice and comparing SHA-256.
