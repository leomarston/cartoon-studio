# How we make a cartoon here (26 December, night)

The owner's words, in order of weight:
1. "Never AI slop." It has to stand next to Regular Show, Teen Titans Go, Ben 10, The Secret Saturdays, Uncle Grandpa, Tom and Jerry, and look like one of them, not like something generated. **Original characters only**, nothing that is somebody's.
2. "The characters, how they're connected, is not at any cartoon level. Some things just don't match, some places don't fit." So: **joints, contacts, light.** That's what `toon.py` is for.
3. **No voices. No subtitles. No writing anywhere** (no letters or digits on signs, boxes, screens). One understands it without a word. 2D only. No AI image or video tools: everything is drawn by our code.
4. Judge it by how it moves, not by one picture. Don't ask him whether it's good; compare and be honest.

## The engine: /home/claude/show/toon/toon.py   (example: shh_cast.py, look at /tmp/cast.jpg)

* `Pic(c, lw).group(parts, shade, root=[(x,y,r)])`: everything in one group is **welded**: one black shape under all parts, all colours on top, no seam at any joint. `parts=[(path,colour)]`, `shade=[(path,colour[,alpha])]` is only seen on the parts (that's your flat hard shadow, markings, stripes). A limb in front of a body is its own group with `root=` a circle at the joint: no line is drawn inside it, so it grows out of the body.
* Shapes: `blob(points)` smooth, `(x,y,0)` is a corner; `tube(points, radii)` a limb of any bend, never crosses itself; `ell`, `rrect`, `poly`, `move`. `Pic.line(points, width, colour, taper)` a brush line.
* Bones: `ik(a, b, l1, l2, bend, stretch)` returns joint, end, how much it had to stretch. **Hang the hand or foot on the returned end**, never on the target. `handp(wrist, angle, kind, size, side)`: hands with bones (`ruhe offen faust zeig griff flach sanft`, or your own curls), always in the same group as the arm or welded to it.
* `Steps(falls)`: footfalls `(picture, foot 0|1, x, y)`. A foot that is down does not move by one pixel. The pelvis follows the feet, not the other way round.
* `Ch((frame, value, how long, ease), ...)`: one control over time; values may be numbers, tuples, dicts or functions of t. Eases: soft pop snap big out fall lin hold.
* `Rope`: scarf, tail, cable. Run it from picture 0.
* `Scene(bg, tint, shadow, rim).frame(cam, layers)`: one light for everybody. Figures get its colour (`tint`), throw **their own silhouette** as a shadow, and may have a rim of light. `cam=(zoom, x, y)`.
* `Lint`: call `bone`, `pin`, `foot`, `jump` in every picture; at the end `say()`. **It has to be empty** (or you can say why not).
* `write(path, frame, n0, n1)` renders, `sheet(path, frame, [numbers])` shows stills.

## Rules that came out of being told off

* Line, colours and light of figures and of places are made for each other: same ink, same hard shadow shapes, same palette. A figure must never look pasted onto a painting.
* A strong pose one can read as a black shape. Hold it (with breathing), then go to a totally different silhouette within a quarter of a second, settle. Eyes go first, then head, body, arms, hands; ears, hair and cloth last. Never everything at once.
* Anticipation before, overshoot after, squash when it lands. 24 pictures a second. A smear or a stretched drawing for what is too fast.
* No thing floats: what lies, lies on something (contact shadow), what's held has fingers round it, what's worn moves with the body. Sizes stay the same from shot to shot. Who leaves the picture to the right comes in from the left.
* Not more than two shots in a row from the side at the same size. Wide, close, from above, from below, over the shoulder. The camera has a reason.
* One place, one small thing somebody wants, it gets worse three times, one turn nobody expected, one last picture that is funny or warm. 30 to 60 seconds.
* No glow, no blur, no gradients on figures (a hard flat light shape is fine). No grey-brown soup: a clear palette, few colours, one accent.
* Children may watch: nobody gets hurt for real, nothing a child shouldn't copy (climbing on stoves, strings round necks, medicine, fire).

## Work

* **Look at your pictures at full size (1920x1080), a lot of them, and at 12 pictures in a row**, not only at small sheets. Write down everything that doesn't fit: a gap at a joint, a foot above the ground, a hand beside the thing, a thing in front that should be behind, a light from the wrong side, a line too thick for its distance. Fix it. Do that until you find nothing for a whole round.
* This machine has two cores and 7 GB. Stills first. Not more than one render at a time per person, `nice -n 5`. Don't kill processes you didn't start. Disk: keep only what you need.
* Sound: `/home/claude/show/pen/snd_kit.py` (`Band` = real recorded instruments, `Kit` = recorded sounds, names as in `/home/claude/show/pen/snd_hill.py`; the CC0 package is in /home/claude/show/sfx/gse/package/public/sounds). Sound is half of a cartoon: every step, touch, look has one. Loudness -16 LUFS. We can't hear: check levels per shot, and that every sound begins on its picture.
* Flash check: `python3 /home/claude/show/tools/flash.py film.mp4` must say OK.

## Learned since (A and B)

* **The place moves too** (B): something behind the windows, a strap that swings, a light that walks through. Then a figure may stand still for half a second and the picture lives.
* **Parts arrive one after the other** (B): eyes two or three pictures early, then head, body, arms, what hangs on them last.
* **Every film needs one good trick with bodies** (B): two of somebody, one under a coat, one inside another's mouth.
* **A shadow stays on the floor** when somebody jumps. It never climbs up the wall with him.
* **In the dark** the eyes are drawn again on top of the darkness, clean white, but not when they are closed, and not through somebody standing in front.
* **Whoever vanishes under something keeps moving**: the coat falls with him in it, a lump that lands and squashes. Nobody disappears for ten pictures.
* `lambda` in a loop remembers the last one, not this one (B).
* Band files are 44100, the film is 48000: resample before you mix (was 9 percent too fast in all older films).

## Learned since (26 December, morning)

* **Look at three films first, as consecutive pictures** (`python3 /home/claude/show/tools/seq.py film.mp4 /tmp/x.jpg start step count columns width`, then open the picture): `/home/claude/show/out/Skycut 1 - First Wind.mp4`, `Nightjar 3 - The Answer.mp4`, `Lost Property 3 - The Shadow.mp4`. That's the bar. Below it nothing goes out.
* **How a film is built here** (copy the pattern): `/home/claude/show/sky/`: `sky_cast.py` (figures), `sky_set.py` (places, painted, without black lines, brush texture baked in), `sky1.py` + `sky1b.py` (all times as constants at the top; one pose function per figure with keys on a `Ch`; one function per shot; `render a b`, stills, `seq a b step`), `snd_sky1.py` (music and noises from the same constants). 1900 pictures render in 3 minutes: backgrounds are bitmaps, only figures are drawn anew.
* `act()`: eyes read the keys two pictures early, head one picture late, everybody breathes, blinks are placed by hand.
* **The rule of the episode in one shot**, without a word: wind, paper wakes. No wind, it's paper. Then SO and BUT, never AND THEN. What solves it at the end was already seen in the first third (the steam from the chimney). What was the obstacle becomes the solution (the basket).
* **The body tells it**: the girl ducks, the beast ducks. Every film needs one such machine that children can play in the yard.
* A hand never lies over a face at the moment that counts. An elbow points down when somebody reaches forward: check the `bend` sign, it depends on the side and the direction. Something held is drawn in front of the hands or between them, so that one can see it.
* Before every cut set the new pose five pictures earlier, otherwise the first picture after the cut still has the old one.
* Cached backgrounds must be bigger than everything the camera ever shows, otherwise the edge is smeared.
* Split screen, picture in panels, a held white picture for three pictures at a hit, a silent close-up of one small thing before the turn: use them, but each one once.
* End: warm or funny, and then one more small thing in the black.
