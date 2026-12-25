# How the real shows move, and how we moved until today

The owner, 25 December, 11:32, in his words: *"always compare it to the level of the known cartoons, like for example, Teen Titans Go, Ben 10, Regular Show [...] Uncle Grandpa [...] and don't look them like from one picture. You should look how the video goes, okay? Only then you can understand if it's that quality or not."*

He is right. So I stepped through two animators' own reels on Vimeo, frame by frame (Teen Titans Go! by S. Cormier, player.vimeo.com/video/328877672, The Amazing World of Gumball by S. Cirillo, player.vimeo.com/video/404933166; pause, then Shift+Right is one frame). And through ours in the same way.

| | They | We, until today |
|---|---|---|
| From pose to pose | 1 or 2 drawings in between, even for a huge change | 5 to 8, softly eased |
| At the end | a little too far, back in 2 or 3 drawings, then nothing moves | keeps drifting and breathing |
| Whoever isn't acting | is completely still | wobbles along |
| Camera | stands still. Or whips, 3 frames, all blurred | creeps in almost every shot |
| Timing | uneven: hangs in the air, then drops like a stone | even |
| Fast moves | one stretched drawing on the way | no |
| Getting somewhere | jump, flip, scurry | slides |

Picture that is new from frame to frame in percent, one change of pose in Teen Titans Go!: 0, 16, 0, 66, 0, 0, 21, 8, 0, 4, then only the mouth. Ours for a comparable one: 4, 5, 6, 6, 4, 2, 1, 3.

**That constant gliding is what looks like AI**, even when every single picture is good. It can only be seen in motion, and neither of us looked.

## What I built (`code/ep1/life.py`, works underneath all shots)
- easing between the same keys on the same frames, but short: the way takes a third of the time
- a camera that only creeps stands still
- ears, lean, squash, free hands: go too far, swing back, stop. Below a small limit nothing is drawn anew
- the shot is read once in advance. Before a big move he winds up, whoever changes place on the ground hops, squashes on landing, and on a fast turn the eyes are shut for one drawing
- whips are blurred

Tool: `tools/strip.py film.mp4 out.jpg from to` puts a move drawing after drawing next to each other, with the percentage.
