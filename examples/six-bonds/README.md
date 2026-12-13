# Six dangling bonds and four symmetry labels

Why do the six carbon neighbors of the silicon-vacancy center in diamond give two individual orbitals and two pairs? [Gali and Maze, Sec. III A and Fig. 2](https://arxiv.org/pdf/1310.2137v2#page=3) describe the orbital symmetries of the ideal split vacancy. Here we construct the combinations from the six carbon dangling bonds, then check the answer by counting fixed sites.

![Relative amplitudes on six carbon sites. Each site on triangle A has an inversion partner on triangle B. The signs match in the upper row and reverse in the lower row.](combinations.png)

[Open the diagram at full resolution](combinations.png). The view is along [111]. Solid and dashed triangles group the sites on opposite sides of Si. The numbers are signed amplitudes before normalization. Silicon marks the origin. This carbon-only basis omits the silicon orbitals that can also contribute to the defect states.

## Pair opposite sites

Use one orthonormal dangling-bond orbital per carbon, with its inward lobe positive. Label the two triangles $A_j$ and $B_j$, with $j=0,1,2$ in both. These labels denote orbitals as well as sites. Three operations generate the ideal $D_{3d}$ group.

| Operation | Action on the labels |
|---|---|
| Inversion $P$ through Si | Swap $A_j$ and $B_j$. |
| Rotation $R$ by 120° about [111] | Add one to each subscript modulo three. |
| Transverse half-turn $S$ | Exchange triangles and replace $j$ with $-j$ modulo three. |

For a parity sign $p=+1$ or $-1$, combine each site with its inversion partner.

$$
c_j^{(p)}=\frac{A_j+pB_j}{\sqrt{2}}.
$$

Inversion sends each combination to $p$ times itself. This gives three even orbitals ($g$) and three odd orbitals ($u$). Within each parity, the threefold rotation cycles the subscripts.

## Separate a uniform sum from two differences

Suppress the superscript while working in one parity sector. The uniform sum

$$
s=\frac{c_0+c_1+c_2}{\sqrt{3}}
$$

is unchanged by cycling the three labels. The transverse half-turn exchanges triangles, so $Ss=ps$. Its sign distinguishes $A_1$ from $A_2$. The even sum has symmetry $A_{1g}$ and the odd sum has symmetry $A_{2u}$.

Every combination orthogonal to $s$ has coefficients that sum to zero. This leaves a two-dimensional plane with the following choice of orthonormal basis.

$$
x=\frac{2c_0-c_1-c_2}{\sqrt{6}},
\qquad
y=\frac{c_1-c_2}{\sqrt{2}}.
$$

The three-site cycle has trace zero because it moves all three labels. The uniform sum contributes one to this trace, leaving $-1$ for the plane. This is the character of the two-dimensional $E$ representation under a threefold rotation. Both one-dimensional representations have character $+1$ there, so no two of them can give that trace.

| Parity | Uniform orbital | Pair of differences |
|---|---|---|
| Even | $a_{1g}$ | $e_g$ |
| Odd | $a_{2u}$ | $e_u$ |

The diagram uses lower-case labels for spatial orbitals. For example, substituting the even combinations into $x$ gives the coefficients $(2,-1,-1,2,-1,-1)/\sqrt{12}$ in the order $A_0,A_1,A_2,B_0,B_1,B_2$. Other orthonormal choices within each pair describe the same symmetry.

## Count the fixed sites independently

Each symmetry operation permutes the six inward-facing orbitals. The character of this permutation is the number of sites it fixes. The identity fixes all six. Each mirror plane passes through Si and one pair of opposite carbon sites. Every other operation moves all six sites.

| Class | Number of operations | Fixed sites per operation |
|---|---:|---:|
| Identity $E$ | 1 | 6 |
| Threefold rotations $C_3$ | 2 | 0 |
| Transverse half-turns $C_2'$ | 3 | 0 |
| Inversion $i$ | 1 | 0 |
| Improper rotations $S_6$ | 2 | 0 |
| Mirrors $\sigma_d$ | 3 | 2 |

For each irreducible representation $\alpha$, multiply its character by the fixed-site count and average over the twelve operations. Only the identity and the three mirrors contribute. Writing $d_\alpha$ for its dimension gives

$$
m_\alpha=\frac{6d_\alpha+3\cdot 2\chi_\alpha(\sigma_d)}{12}.
$$

A mirror is inversion times a transverse half-turn. Its character is therefore the parity sign times the half-turn character, which is $+1$ for $A_1$, $-1$ for $A_2$, and zero for $E$.

| Representation | Dimension | Mirror character | Copies |
|---|---:|---:|---:|
| $A_{1g}$ | 1 | +1 | 1 |
| $A_{2g}$ | 1 | −1 | 0 |
| $E_g$ | 2 | 0 | 1 |
| $A_{1u}$ | 1 | −1 | 0 |
| $A_{2u}$ | 1 | +1 | 1 |
| $E_u$ | 2 | 0 | 1 |

The fixed-site count gives $A_{1g}\oplus E_g\oplus A_{2u}\oplus E_u$, accounting for $1+2+1+2=6$ spatial orbitals. The count uses only the geometry and the chosen carbon basis. Electron occupations and the many-electron spin require additional information.

## Reproduce the construction

From the repository root with the [pinned dependencies](../../requirements.txt), print the amplitudes, normalization factors, fixed-site counts and multiplicities. The [tests](../../tests/test_six_bonds.py) also build the site maps from Cartesian coordinates and compare the characters of the constructed orbitals with all twelve operations.

```sh
.venv/bin/python examples/six-bonds/six_bonds.py
.venv/bin/python -m unittest discover -s tests -p test_six_bonds.py
```

To regenerate the diagram, run the [same script](six_bonds.py) with an output path.

```sh
.venv/bin/python examples/six-bonds/six_bonds.py --plot examples/six-bonds/combinations.png
```
