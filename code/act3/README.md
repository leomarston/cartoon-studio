# act3: the action look, drawn from a posed life model

The step that made the difference: **stop placing outlines by hand for every angle.** A figure is posed as smooth solids (bones, muscles, cloth, fingers), looked at through a real lens, and only its *edges* and its *shadow shape* are kept. Those are then inked and painted flat like any 2D drawing. Nothing is ever shown as 3D.

What that gives us for nothing: right anatomy, arms that come at the camera, the same face from every side, shadows that follow the form, shadows on the ground, any camera angle.

| file | what it does |
|---|---|
| `eng.c` | finds, for every pixel, how far away the figure is, which way it faces and which part it is (`gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC eng.c -o eng.so -lm`) |
| `model.py` | `Mod` builds solids, `Cam` is the lens, `draw()` makes the drawing: two tones with a hard edge, rim light, thick-thin tapered ink that fades where two forms join, faces and folds drawn as flat shapes and pressed on to the surface. Needs `ink.py` (the lunch pen: curve, path, Sheet) |
| `boy.py` | the boy: body, hands with real fingers, hair in locks, face with expressions, `ik()` |
| `cast.py` | the skip that eats the street, the chilli hero, a car, a hydrant |
| `sets.py` | the street at dusk: every wall is painted flat once and hung in space |
| `anim.py` | keys and easing, cloth for the scarf, dust, fire, steam, debris, speed lines, impact stars, camera shake |
| `shots.py` | the 16 shots; `python3 shots.py 6 s1 s2` writes a strip to /tmp/sh.jpg |

Rules that keep it looking drawn: poses change on twos, holds are really held, the camera may move on ones; line thinner with distance; no smooth shading anywhere; effects are flat shapes without gradients.
