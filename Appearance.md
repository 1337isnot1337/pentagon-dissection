# Which drawing looks simplest?

**OpenAI Codex and Cinna Davis**

For a small print we would use the **182-cut drawing**. Follow the broad blue band from the upper left down to the base. In the 187-cut drawing a small triangle and an extra bend interrupt the band. The 187-cut version has two fewer tiny patches per color, so it is also worth trying at full size.

| 182 cuts | 187 cuts |
|:--:|:--:|
| ![The 182-cut pentagon in two blues and two warm shades](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Coast-182.png) | ![The 187-cut pentagon at the same scale and in the same palette](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Coast-187.png) |

Save the [comparison viewer](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/Appearance.html) and open it locally. Choose any two drawings. Select a swatch to isolate one color. **Tiny patches** highlights the smallest regions. For a wall print the two drawings are also available as vectors at <https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Coast-182.svg> and <https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Coast-187.svg>.

## What changes when the colors get closer?

The **Coast** and **Quiet** palettes give a tile and its rotated copy two shades of blue. Their reflections get two warm colors. Select **Group pairs** to see the boundary between the two families. For example, the 200-cut version has the shortest boundary between families in this comparison, even though its four-color seams are longer than those in 182. The [animation](https://github.com/1337isnot1337/pentagon-dissection/tree/main/animation) uses four more distinct colors to make the moving copies easier to follow.

Here a region means a connected component of the interior. Two regions that meet only at a point count separately. A tiny region covers less than **1/400 of the whole pentagon**. We chose this threshold to compare small details. All lengths exclude the outer edges and use a pentagon side as the unit.

| Cuts | Regions per color | Tiny per color | Total seam length | Regions per pair | Length between pairs |
|--:|--:|--:|--:|--:|--:|
| 168 | 36 | 14 | 31.8488 | 26 | 17.5796 |
| 170 | 31 | 15 | 28.9389 | 21 | 16.7663 |
| 182 | 27 | 11 | **27.7045** | 17 | 15.7190 |
| 187 | 27 | **9** | 27.7413 | 18 | 15.6095 |
| 198 | 30 | 12 | 30.7326 | 21 | 18.4464 |
| 200 | 28 | 12 | 28.7441 | **15** | **15.3124** |
| 208 | 27 | 10 | 29.4882 | 20 | 17.5414 |

The 187- and 200-cut examples came from changing the color assignments on a subdivision of the pentagon. Every accepted assignment keeps the same four rigid motions. The table compares seven examples. The best figure in each column can change as the search continues.

## Checking the drawings

If the perimeter of one color is $p$, summing the perimeters gives $4p$. This counts every interior seam twice and the outside perimeter once. The seam length is therefore $(4p-5)/2$. For the length between pairs use $(2b-5)/2$, where $b$ is the perimeter of the union of a tile and its rotated copy.

Run these commands from the root of a checkout of <https://github.com/1337isnot1337/pentagon-dissection>. They use only the Python standard library.

```sh
python3 -B exact/appearance.py
python3 -B exact/compare_viewer.py Appearance.html
python3 -B upstream/verify.py exact/Examples/visual-187.txt
python3 -B upstream/verify.py exact/Examples/visual-200.txt
```

The first program checks the four copies against the pentagon, joins cells along intervals of positive length and compares areas exactly. It uses floating point for the displayed lengths. The second matches every plotted vertex to a unique projected certificate vertex and checks all four oriented boundaries, including the tiny patches, in exact coordinates. The last two commands run dtq1997's separate checker.

OpenAI Codex searched for the drawings, implemented the viewer and checked the geometry. Cinna Davis proposed comparing visual simplicity. If you use this comparison, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Appearance.md>. The original construction is by dtq1997 at <https://github.com/dtq1997/polygon-dissection>.
