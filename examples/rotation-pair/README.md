# Which orbitals rotate together?

Two even orbitals can each retain half their weight after a rotation, while their difference rotates entirely out of the pair. A second pair can retain every combination even when its two energy levels split. These exercises use the [six carbon bonds](../../examples/six-bonds/README.md) to show how each result arises.

![Panel a shows the separate orbital weights crossing at 50 percent while the minimum falls to zero. Panel b shows two levels splitting about 1.25 while the pair retains all its weight.](rotation.png)

Both panels use an exactly solvable spinless model. The energies are dimensionless. The calculation uses no SiV wavefunctions or energies from density functional theory.

## 1. Find a combination that escapes

Use the even sector of the six bonds. The uniform orbital $s$ stays fixed under the physical rotation $R$ through 120°. In the orthonormal basis $x,y$ of the $e_g$ pair, the rotation acts as

$$
Rx=-\tfrac12 x+\tfrac{\sqrt{3}}2 y,\qquad
Ry=-\tfrac{\sqrt{3}}2 x-\tfrac12 y.
$$

**Try the pair $x,s$.** Both orbitals pass inversion. Rotating $x$ sends three quarters of its weight into the missing orbital $y$. The pair retains only $1/4$ of the weight of $Rx$.

Panel (a) moves continuously from the correct pair to this choice. Hold $x$ fixed and replace $y$ by $u_\theta=y\cos\theta+s\sin\theta$. The angle $\theta$ changes which plane we test. The physical rotation stays at 120°.

For the matrix $Q=(x,u_\theta)$, form $M=Q^\dagger RQ$. Each column of $M$ contains the amplitudes retained in the plane after rotating one orbital. Squaring the column norms gives the dashed and dotted curves. For any unit coefficient vector $c$, the retained weight is $\|Mc\|^2$. Its minimum is the square of the smallest singular value of $M$.

$$
W_{\min}=\sigma_{\min}(M)^2
=\left(1-\frac32\sin^2\theta\right)^2.
$$

To see the last equality, take the unit normal $n=-y\sin\theta+s\cos\theta$ in the three-dimensional even sector. The original and rotated planes share a direction with unit retention. Along the perpendicular direction in the rotated plane, projection retains the squared dot product $(n\cdot Rn)^2$. Substituting $y\cdot Ry=-1/2$ gives the solid curve.

At $\sin^2\theta=2/3$, or about 54.74°, both columns of $M$ equal $(-1/2,1/2)^\mathsf{T}$. Each orbital retains 50%. Their normalized difference $(x-u_\theta)/\sqrt{2}$ retains zero. Changing the basis within this plane can change the two column weights, but it leaves $W_{\min}$ unchanged.

### Why check the phases?

Full retention means the candidate space closes under rotation. Two separate invariant singlets also pass that test. The eigenphases distinguish them.

| Closed space | Minimum retained weight | Rotation eigenphases |
|---|---:|---|
| Exact pair $x,y$ | 100% | −120°, +120° |
| Two invariant singlets in a separate model | 100% | 0°, 0° |
| Entire even sector $x,y,s$ | 100% | −120°, 0°, +120° |

The script checks closure before reporting phases. Adding the missing normal $n$ to the tilted plane restores the entire even sector.

## 2. Split the levels while keeping the same plane

**Predict what happens to the rotation weight if the two partners shift in opposite directions.** Start from equal couplings $t$ around each triangle and $v$ between inversion partners. With inversion $P$, the six-site Hamiltonian is

$$
H_0=t(R+R^\mathsf{T})+vP.
$$

For parity $p=\pm1$ the uniform orbital has energy $2t+pv$ and both partners have energy $-t+pv$. Now add an adjustable bias to the even pair.

$$
H=H_0+\frac{\delta}{2}(xx^\mathsf{T}-yy^\mathsf{T}).
$$

At $t=-1$ and $v=0.25$, the two energies become $E_x=1.25+\delta/2$ and $E_y=1.25-\delta/2$. The dots in panel (b) mark $\delta=0.20$, where the levels are 1.35 and 1.15. The pair still spans the same plane, so its minimum retained weight remains 100%.

The bias preserves inversion. It breaks the threefold symmetry of the Hamiltonian for every nonzero $\delta$, as measured by the Frobenius norm $\|HR-RH\|_F=\sqrt{3/2}\,|\delta|$. This example separates a test of the orbital space from a test of the Hamiltonian.

For projected electronic states, first check how much of each full wavefunction the chosen orbitals capture. Normalizing a small projection can hide missing weight. The bias here illustrates a mathematical possibility and gives no microscopic explanation for a measured splitting.

## Reproduce the exercises

From the repository root with the [pinned dependencies](../../requirements.txt), run the [calculation](rotation.py) and [tests](test_rotation.py).

```sh
python3 -B examples/rotation-pair/rotation.py
python3 -B examples/rotation-pair/rotation.py --plot build/figures/rotation.png
python3 -B -m unittest discover -s examples/rotation-pair
```

The plot command checks both scans against the exact formulas before saving the figure. The tests also recover the two-dimensional projector from the numerical eigenvectors and check that it stays fixed.
