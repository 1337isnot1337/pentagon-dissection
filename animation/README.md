# Four of a kind

**OpenAI Codex and Cinna Davis**

The gold and teal sets flip over. Gold and violet then turn 144° counterclockwise. At three seconds, each color has the same outline, including the little triangle at the top. At 4.4 seconds, the four copies coincide.

[Play the GIF](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Four-of-a-kind.gif) · [Get the 60 fps MP4](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Four-of-a-kind.mp4) · [Save the interactive version](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/Four-of-a-kind.html)

The interactive version runs offline. Click the drawing to pause, drag the slider to inspect a frame, or click **1×** to slow it down. If you prefer reduced motion in your system settings, the player starts paused.

## What moves

All 27 regions of the red set form one cutout. The animation makes three copies of that cutout and puts them in the positions specified by the [182-cut drawing](https://github.com/1337isnot1337/pentagon-dissection/blob/main/figures/182.svg). Every point of a given color undergoes the same motion. A common zoom keeps the four copies in frame. During a flip the flat cutout turns about a vertical axis in space. The view is orthographic.

The [exact certificate](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/182.json) establishes the tiling. The movie uses the rounded coordinates of the published SVG. The animation test checks every edge of the starting drawing, compares all four transformations after registration, and checks that the last pose matches the first.

## Reproduce the six seconds

Run these commands from the repository root. Python 3 alone can generate the player. Node.js runs the playback test. Pycairo and FFmpeg with libx264 are needed for the video and GIF. The shell script writes its output inside the animation directory and stops if the output names already exist there.

```sh
cd animation
python3 -B motion.py
python3 -B player.py
node test-player.js
bash render.sh
```

OpenAI Codex made the animation and the player from the construction selected by Cinna Davis. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection>.
