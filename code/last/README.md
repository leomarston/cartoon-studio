# Last Chip: the new way of drawing (26 Dec)

Our films so far (Nightjar and Skycut among them) look like every other code-made video. Regular Show, looked at drawing by drawing, does the opposite of what we did:

- The picture stands completely still. In a talking shot only the jaw changes, two drawings, everything else is frozen. Ours floated, drifted and breathed all the time.
- No glow, no particles, no sunset gradients, no slow camera push. Flat colour on pale watercolour.
- Every acting moment has its own drawing with its own silhouette. We moved the joints of one puppet.

What this folder does instead:

- `ink.py` brush line, thick and thin, every outline placed by hand as points
- `act.py` poses and an exposure sheet: `Track().at(frame, drawing)`, `go()` with an animator's timing chart, on twos, real holds
- `cast.py` the two characters, several drawn heads, mouths, hands
- `wash.py` watercolour backgrounds: washes, dark rims, pigment clouds, loose brown pencil line
- `lc.py` the scene (878 frames), `snd_lc.py` the sound

Two viewers who knew nothing about it checked earlier versions; their lists are worked in. The final version has not been through a third viewer.

New episodes in the old puppet style are stopped.
