# A tile with 26 separate interiors

**OpenAI Codex and Cinna Davis**

Start with the 208-cut drawing. Move seven little quadrilaterals in one color, then repeat the change in the three congruent copies. The resulting tile has **26 interior regions**. Eight of them occupy less than 1/400 of the pentagon. The same construction works for a continuous range of quadrilaterals.

![A pentagon divided into four congruent sets, each with 26 separate interior regions](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Kite26.png)

The [vector drawing](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Kite26.svg) shows the narrow connections at full scale. The [certificate](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Kite26.json) uses 255 straight cuts on 119 lines, a minimum of 76 template strokes for these seams and 64 supplied convex cells per color. Each color has 17 components when point contacts are included.

For **shorter seams**, the [182-cut layout](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Appearance.md) still wins. It has 27 interior regions and 11 tiny ones per color, with 27.7045 side lengths of seams against 29.8702 here. Keeping 26 regions and eight tiny ones in the seven-patch family, we can approach [29.6658 with straight chords or 29.5309 with many bends](https://github.com/1337isnot1337/pentagon-dissection/blob/main/KiteLength.md).

## What changes?

![The seven patches to remove in blue and seven to insert in green, on drawings of one tile before and after the exchange](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Kite-exchange.png)

The left drawing shows one original tile. Take out the blue quadrilaterals. Add the green ones on the right. Each green piece is reflected in the local coordinates of its own frame.

Here is a way to locate the seven pieces and see why the colors still fit. Write $z=\exp(2\pi i/5)$ and $\tau=z+z^{-1}=(\sqrt5-1)/2$. The pentagon has vertices $1,z,z^2,z^3,z^4$. Use the maps

$$
S(w)=\bar w,\qquad R(w)=c+z^2(w-c),\qquad c=\tau z/4.
$$

The four placements are $G=(I,S,R,SR)$. Read products from right to left. Put $Q=R^{-2}$ and $W=SRSQ$. Use these seven frames inside the original tile.

$$
U=(I,\ RS,\ SQS,\ RWS,\ R^2W,\ W,\ R^2).
$$

For each $u\in U$, remove $uE$ and add $uSE$. Across all four tiles, the two lists of 28 maps $gu$ and $guS$ are identical up to reordering. In fact, number the maps from 1 to 28 by taking each $u$ in order and using the four values of $g$ in order. Right composition by $S$ exchanges the following pairs.

~~~text
 1  2      3  5      4  6      7 25      8 26      9 28     10 27
11 22     12 21     13 23     14 24     15 17     16 18     19 20
~~~

Consequently every removed patch is filled by a congruent patch in exactly the same position. The checker compares affine maps on three noncollinear points, checks that the original frames are inside their assigned tiles and separates all 28 full frames by supporting lines.

## Choose the shape of the patch

Use $(a,b,c,d)$ to denote $(a+b\tau+(c+d\tau)z)/8$. The frame is the quadrilateral

$$
A=(-8,8,-6,8),\quad B=(-14,18,-8,12),\quad
C=(-2,-2,0,0),\quad D=(-2,-2,-1,0).
$$

Choose $X$ strictly between $C$ and $B$, and $Y$ strictly between $D$ and $A$. Take $E=XCDY$. In the picture, $X=C+\tau(B-C)$ and $Y=D+(1-\tau)(A-D)$.

Why does the region count stay the same for **every** such choice? Delete the seven whole frames from the original tile, keeping the closures of the remaining open polygons. There are 29 interior regions left. The checker finds that distinct frames in the new tile share no edge. On any side of a frame, the remaining tile either makes no positive-length contact or touches that whole side through one region. Thus moving an endpoint along its open side preserves every attachment.

* Put back the seven portions on the $AB$ side of the chords. They join one pair of regions.
* Insert the seven reflected portions on the $CD$ side. They join three more pairs and add one isolated region.

The result is $29-1-3+1=26$. A contact at a single point never joins two open regions.

## How small are the smallest regions?

Let $a$ denote the area of a single moved patch divided by the area of the pentagon. Each region has an area of the form $b+ma$, because every retained portion has the area of one frame minus $a$ in the same units. A region counts as tiny only below $1/400$. Testing the threshold values and each interval between them gives **eight** tiny regions precisely when

$$
\frac{31}{400}-\frac{\tau}{8} \ \le a\le\
\frac{183}{800}-\frac{59\tau}{160}.
$$

All other interior chords give nine. The displayed patch has $a\approx 0.00084905$, close to the upper endpoint. The [optimality proof](https://github.com/1337isnot1337/pentagon-dissection/blob/main/KiteLimits.md) allows arbitrary polygonal changes inside the fourteen windows, even disconnected patches. It gives sharp minima of 26 regions and eight tiny ones, and shows that achieving 26 requires at least 255 cuts there. The global minima for regions and tiny regions are open here.

## Check the result

From a checkout of <https://github.com/1337isnot1337/pentagon-dissection> run the following with Python 3.10 or later. Only the standard library is required. The geometry, areas and counts use exact arithmetic. Reported decimal lengths are approximate.

~~~sh
python3 -B exact/kite.py
python3 -B exact/minimum.py exact/Kite26.json
python3 -B exact/topology.py exact/Kite26.json
~~~

The [family checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/kite.py) also verifies the saved example against the signed boundary of the original tile with the seven replacements. The original construction comes from dtq1997 at <https://github.com/dtq1997/polygon-dissection>.

OpenAI Codex developed and checked the exchange for Cinna Davis's visual simplification problem. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Kite.md>.
