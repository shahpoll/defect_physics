# The split vacancy

In the ideal diamond structure, two adjacent carbon sites lie on a [111] axis. A silicon atom sits midway between those vacant sites. Three carbon neighbors lie above Si and three below it. In the [63-atom input](../occupations/inputs/equalA.in) all six Si to C distances are 1.94352 Å.

![The oblique view shows the six nearest carbons in blue, surrounding diamond carbons in gray and silicon in gold. The axial view labels the six neighbors by their positions in the input.](structure.png)

**Panel a** shows the two closest shells around silicon. The rods connect nearest carbon neighbors and show the six directions from Si to the first shell. The radii are for visibility. The positions come directly from the periodic cell, with each atom moved to its nearest image about Si.

**Panel b** looks down [111] toward Si. C1, C3 and C5 form the near triangle. Their inversion partners are C26, C44 and C54. These are one-based atom indices in the 63-atom calculation. The [six-bond model](../../examples/six-bonds/README.md) uses the same order for its A and B triangles, starting at the top and bottom respectively.

| Operation about Si | Image of C1 | Image of C26 |
|---|---|---|
| Inversion | C26 | C1 |
| +120° around [111] | C3 | C44 |
| −120° around [111] | C5 | C54 |

The [renderer](draw.py) projects the input coordinates onto a right-handed frame. The vertical direction in panel b is the component of the Si to C1 vector perpendicular to [111]. This convention also fixes the rotation sign in the [spin-density test](../occupations/orientation.md).
