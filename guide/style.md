# What the owner wants

The level of Regular Show, Ben 10 (Omniverse), Scooby-Doo Mystery Incorporated, Uncle Grandpa, Gumball, The Secret Saturdays, and Tom and Jerry for the wordless comedy. He asks for newer shows as the yardstick, 2010 and later. About 20 episodes per show, several shows, good enough for television.

## Fixed rules

1. Everything is 2D.
2. No voices and no subtitles. Every story is understood without a single word.
3. Our own characters, names and places. Never copied ones. Old free stories may be used.
4. Every show has its own hand: other shapes, other line, other colours, other backgrounds, other music.
5. Don't ask him whether something is good. Put it next to real frames of the shows above and judge it yourself. If it is not fully at their level, it is slop: redo it. Show him only what holds.

## What he threw out, and why

Ten shows in print styles (woodcut, cut paper, shadow puppets): "looking the same", not cartoon-like, and the synthetic sound effects were slop.

## What the real frames showed when we held ours next to them

- Their line is 3 to 5 px at 1080p and swells a little. Ours was 7 px and even: that looks like a sticker or a phone game.
- Their figures are flat colour, at most one small hard shadow under hair or chin. No gloss, no gradients on figures.
- Their colours are muted, with one dominant hue in each background. Ours shouted in four hues.
- Their figures stand in three-quarter view, with cheeks, muzzles, brows, creases, and a new drawing for every pose. Ours were frontal mascots with turning parts.
- Their backgrounds have a plan of light and shadow, a dark shape in front, diagonals. Regular Show uses loose ink and pale washes, Mystery Incorporated deep colour and strong shadows, Omniverse flat angular shapes in blue and black.
- They crop and overlap the figures. Ours were small, centred, with gaps.

## Movement and sound

Anticipation, squash and stretch, takes, smears, impact frames; something happens every two seconds; a held pose never stands completely still. Recorded sounds only, one per hit, exactly on the frame, and music that follows the action. Nothing children could dangerously imitate.

## 25 December, night: looked again, at large frames, and what they really do

He said: "There's certain type of things that they do that make them actually look like cartoon animations, not like AI generated slop." By B, from frames of Regular Show (The Lost Tapes, 2026), Ben 10 (2005), TMNT (2003) and two Uncle Grandpa drawings.

**What made ours look generated:** a thick line all the way round everything, shapes melted out of balls (nothing has a corner), glow, blur, light cones, a rim of light, shiny pupils, an empty stage, a cute mascot in purple.

**What they do**

| | |
|---|---|
| Line | 3 to 4 px at 1080p, almost even, thins out only where it ends. It has gaps. Lines inside are as thin as outside |
| Shape | straight against curved, with corners. Never the same left and right |
| Colour on figures | flat. A second tone only as a hard edged shape: a belly, one side in shadow. No gradient, no glow |
| Black | whole areas: hair, a collar, a bag. Ben 10 is two thirds nearly black at night |
| Eyes | a white, a dot at the edge, no shine. The feeling is in the lid (a straight cut) and in the brow (one short thick stroke) |
| Mouth | small, not in the middle, single teeth |
| Arms | the same width all the way, one clean curve. Fingers short and pointed |
| Who | odd and particular: a plaster, a bitten ear, somebody else's bottle cap. Somebody one could have met |
| Place | painted with water, brown thin pen, paler than one thinks. Things in it that belong to somebody. Ben 10: dark, grain, diagonals |
| Picture | they overlap, they are cut off, different heights, something dark in front |

Paula Spence, art director of Regular Show, to her own team: "Don't render so much."

`code/pen/` draws like that: outlines are points put by hand (a corner is a corner), `python3 code/pen/still1.py bg`. **Everything in `code/vol/` is finished with as a way of drawing.** What it taught (timing, spacings, who does what in a scene) stays.

## How it moves (26 December)

The owner's words: ours move "like robots" and "like slideshows". Looked at real clips one picture after the other, then measured ours.

**What the shows do**

* Somebody who stands still (Regular Show): the body holds, only the head sways a little, about six drawings in a circle, slowly.
* Somebody who hits the air (Regular Show): head and body stay completely still, both arms go round in big bows, opposite to each other, bent like a hose.
* Somebody who is busy (Ben 10): head and body don't move at all. One hand does something exact and small. **Behind him the sky slides.**
* Somebody who charges (Ben 10): from tiny at the back to a mouth that swallows the picture, in about one second.
* A blow (an old public domain film, seen by A): half a second nearly still, then a quarter of a second with three quite different silhouettes, then settled, leaning the opposite way.

**What was wrong with ours:** one thing happened in one to three drawings, then everybody stood. All parts of a body left at the same time and arrived at the same time. Hands went in straight lines. The camera stood, always from the side.

**What `code/pen/act.py` does about it**

1. Poses stay what they are. A *track* says when which **part** of a pose arrives: eyes two pictures early, then the body, head 1.5 late, upper arm 1, forearm 2.6, hand 4.2. The ear is a spring and comes last.
2. Arms are mixed in their joints, not from point to point: hands go in bows by themselves.
3. Every move has a shape: `pop` (back a bit, over it, back), `snap`, `big` (long wind-up), `fall`, `soft`.
4. A pose may be a function of time: a run cycle, legs that spin on the spot. One can go over from any pose into it.
5. What is very fast gets long (`smear`): the points at its back stay behind.
6. Fast scenes: every picture a new drawing. Quiet acting: every second one. The camera always moves on every picture.
7. Cut in the middle of a movement, never after it.

## Acting (26 December, later)

Looked at three quiet moments in the real shows, one picture after the other.

* Somebody who sits and grumbles (Regular Show, arms crossed): **one strong pose, and it holds.** Only the head nods, two drawings, and the brow. A pose one can read as a black shape does the acting, not a lot of movement.
* Two who shout at somebody (Regular Show): both arms stretched out to the side, completely still. **Only the mouths change**, a new shape every second or third picture, from wide open to a small beak.
* Ben shows his watch (Ben 10): his fist is **in front of his own mouth**, half the smile is hidden, his hair is cut off by the picture. Near things cover far ones.

`code/pen/couch.py` has what was missing: him from the front, sitting; `AL`, seven poses for the arms (lap, crossed, chin on hand, hips, shrug, press, point); fourteen mouths; `face` from -1 to 1, a head that really turns (`tw` in `turn.front`: what's near the nose goes further than what's near the ears; from .5 on it's the side drawing).

And light that tells the story: in `remote.py` one never sees the television. One sees what colour they are.

## Day (26 December, night)

`balcony_bg.py`, `capture.py`: the first place outside.

* **The sun makes the picture:** every bar of the rail lies on the floor once more. One low light, shadows with an edge, all in one direction (`capture.shadow`), and a thin warm line on the side of a figure the sun comes from (`capture.put`).
* Three layers: something big, dark and blurred in front of the lens (leaves), the figures, the pale street a long way down.
* **Somebody very big next to somebody small.** First one sees her feet only.
* **Arguing without words:** hand out / point at it / point at one's own head / hand out again, each a held pose of about 16 pictures. Then all of it at once. The other one answers with nothing but the head: tilted left, tilted right. A bird has no brows; the joke is that she has only one face.
* A trumpet cut into syllables (`capture_sound.wah`) says exactly what he's shouting.
* Last picture first: the end (the mountain of caps) was there before anything else. Everything before it makes one believe there's only one cap.

## 26 December, 13:13: the art style itself

He said: "Look at the art style of theirs and art style of yours. [...] Yours are slop, theirs are Cartoon Network level." And: "I want you to one-to-one use their art style, okay? Nothing different. Use their art style 100%."

So the old way of drawing is finished with: no hard shadow strip on objects, no wavy flat sky bands, no vector places. How a picture is made now follows the real show, measured on a frame of Regular Show (The Lost Tapes). The characters and places stay our own (rule 3).

| | |
|---|---|
| Figures | flat colour, no shade at all. One black line, same width everywhere (4.4 px at 1080p), inside lines about 3 px with thin open ends. Two colours inside a figure meet without a line |
| Eyes | plain white circles that touch, a small dot for a pupil that leans on the edge. The lid is a straight cut |
| Bodies | one long bean. Arms are hoses of one width, open where they leave the body. Four fingers, round single teeth |
| Things | furniture and vehicles are drawn like the figures |
| Places | real watercolour: rough paper, blotches, blooms, dark edges, the green changes inside one tree. A thin tinted pen, paler further away. Pale and few colours, white paper for clouds |
| Movement | they hold still. Only eyes, lids and mouths change, on twos; then one quick change to a whole new pose. Heads sway a few degrees while talking |

The tools are in `code/park/`: `aquarell.py` paints places, `tusche.py` draws figures, `wer.py` has two finished figures, `ort.py` one place, `sofa1.py` a whole short film. Pictures: `work/park/`.

## 26 December, 15:00: next to moving clips, at last

The owner asked whether we've compared the *animation* with Scooby-Doo, Ben 10 and Regular Show. We hadn't, not the new films: the new look was measured on one still. So B looked at short loops of Scooby-Doo (Where Are You and newer ones), Regular Show and Ben 10, several pictures each, beside "Tickets, please". No Mystery Incorporated among the loops, only its title pictures.

| | theirs | ours |
|---|---|---|
| Line, flat colour, eyes, painted places | Regular Show | near it, on a still |
| A run | the whole body is redrawn: back bends and stretches, one leg right out in front, the other right behind, head pushed forward, tail and hair arrive later | the legs change, the body is the same bean. The toad runs looking straight at us |
| Before a run | legs spin on the spot, then he's gone and a ring of dust stays | they're just gone, white lines |
| Two together | one carries the other in his arms, or sits on his shoulders, for a whole chase | they stand side by side |
| Camera | tilted ground, somebody runs at us until his beak is cut off, a trunk or a shoulder in front | a wall, straight on, everybody the same size, small |
| Light | dark place, bright figures, a shadow under everybody | same brightness everywhere, nobody has a shadow |
| Faces (Scooby) | brow, eyes, ears, mouth and cheeks all go to a new drawing | pupils and lids move, the head stays |
| Ben 10 | a second, darker tone on every figure, hands in front of the face, fast swaps from very near to far | nothing like it yet |

Order of work: 1. a run and a walk with a new body in every drawing. 2. carrying, holding, climbing on somebody. 3. heads for feelings. 4. camera with something in front and a tilted ground, figures at least half the height of the picture, shadows under feet. The next film doesn't go out before 1 to 4 have been held next to these loops.

### How far that got (26 December, evening; `code/park/wer6.py`, film `spiel.py`)

Done: 1, 2, 3 and most of 4. What did it:

* **A figure is a spine first** (`lama_frei`): five or six points from the rump to the throat, a different curve in every drawing, thickness along it. Legs, arms and head hang on that. Then a run is three really different bodies and the same three with the other leg.
* **A face is a whole head**, not a set of sliders (`kopf_lama`, `kopf_kroete`): nine each, with their own skull, ears, hair, teeth, brow. Go from one to the next without anything in between, hold it for a second.
* **Whoever's carried is drawn between the arms** (`traegt`, `umarmung`): far arm, body, the other one, near arm.
* **A smear's a third thing**, neither pose (`streif`): the figure in stripes, in its two colours, for three or four pictures.

Still short of the loops: the head doesn't change *while* he runs, clothes and ears hardly drag behind, no second tone on anybody (Ben 10), hardly ever something big and near in front.

## 26 December, evening: the action look (`code/licht/`, film `licht1.py`)

Regular Show is one house. Ben 10, Mystery Incorporated and the Turtles are another, and it is built differently. What the loops show, and how it is drawn here:

- **Two tones, hard edge.** Every shape has a light and a dark side with a sharp border, never a soft shade. The border comes from moving the same shape towards the light and keeping the overlap (`zwei.Zt.form`), so it always follows the form.
- **Thin line, and none where it is black.** On a dark figure the edge is a bright rim on the side away from the lamp, not an outline.
- **Light is a thing in the picture.** Lamps, eyes and the belly glow over everything, without a line. The colour of the place goes down when a lamp goes out.
- **Night places are flat and lean.** Houses are slabs of blue, violet and green with hard slanted shadows and a dry-brush grain, not watercolour.
- **Black things right at the front.** Posts whip past in a chase, a doorway frames a face.
- **Fast cuts.** 34 shots in 80 seconds. A roar gets a speed-ray background instead of the place.
- **Nobody freezes.** A standing figure breathes, blinks, and its hem drags behind. After a hit the body swings and settles (`exp(-v*.3)*cos(v*.75)`), it does not stop on the spot.

Still short of theirs: faces hold one expression through a whole run, the creature has three body poses and is bent from those, and turning a head is a cut instead of drawings in between.

## 26 December, 16:16: "This is AI slop to every inch. Compare it to Ben 10. Any scene."

So one scene of theirs next to one of ours, drawing by drawing: a big creature running and swinging at night (giphy, `ben-10-ben10-humungousaur-5Kd79sYyoyRITuAOPc`) against the chase in "Last light". What makes ours slop, in the order it matters:

1. **Nobody turns in space.** Theirs shows back, shoulder and face of the same body within one second. Ours are paper figures that slide sideways along a wall. No effect on top repairs that.
2. **Nothing comes at the lens.** Their arm crosses the picture right in front of us and ends as a fist in the camera. Ours keep the same size and the same distance.
3. **No weight, no build.** Their body is slabs that overlap, with a line where one lies on the other. Ours are sausages.
4. **Too much of everything.** They have dull colours, mostly the dark tone, a thin strip of light, and nearly nothing behind. We have a hundred lit windows, glow and strong colours everywhere, all equally sharp.
5. **The stock story.** Child in a yellow raincoat, lantern, dark monster with big eyes that turns out to be nice. Everyone has seen that one from a machine.

**So figures are built from volumes now** (`code/masse/`): joints and bulk underneath, a renderer that gives back flat tones and ink lines, feet that stay where they were put, hands that are sent to a place, a lens with perspective. `koerper.py` is the body, `probe1.py` the first shot with it. "Thick fog" (`code/licht/nebel1.py`) was finished in the old way and is not being sent.

Before a film: hold one shot next to theirs first.

Compile once: `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC strahl.c -o strahl.so -lm`

### What gives a Claude-made cartoon away (looked at some on github and ohmyopus, 26 December)

A box or an egg with stick arms, big shiny eyes and red cheeks. It stands in the middle, seen from the side, on a line, in front of nothing, and slides or bobs. Poses fade into each other instead of moving. It is small, sweet and wants something. Everything is centred, clean and the same size. Ours had most of that: the black blob with glowing eyes, the child, the side view.

So, for us: people with an age, a job and a face that has seen things. Nobody cute. A lens that stands somewhere, low, tilted, behind a shoulder. Something big in front. A joke that comes from who they are, not from being sweet.

**`code/hof/`** is that, with the pen from `code/act3/`: Hilde, who has run the car yard for thirty years (`leute.py`), the boar who wants his car back, a dull yard (`platz.py`), and a first scuffle in three cuts (`rauf.py`).

### No models. Drawings (owner, 26 December, 16:57)

"The biggest problem is that yours look like 3D. Those are 2D cartoons. They are actually art, not model designs. Yours are more like 3JS designs." So the posed models (`code/act3`, `code/masse`, `code/hof`) are out. What a Ben 10 or Turtles frame really is, seen large:

- a thin, even, dark line. Inside the figure only a few, and they end in the open
- big clean areas of one colour. One shadow colour, one strip along one side, with corners. Nothing computed, no cast shadows on the body
- signs, not anatomy: an eye is an almond with a thick upper lid and no line below, a brow is a black slab, a nose is two strokes, a mouth is one stroke
- hair is one dark shape with one lighter band
- straight against curve, real corners at elbows, jaw and shoulders
- only the background is painted, and it has no lines

`code/blatt/`: `stift.py` (points set by hand, fill, line), `mal.py` (painted backgrounds), `hilde1.py`, `eber1.py` (two characters), `zwei.py` (both in one picture, `work/blatt/zwei.jpg`).
