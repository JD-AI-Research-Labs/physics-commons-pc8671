# A sharp Weyl count for a flux pole anywhere in a rectangle

**Partial result for [Physics Commons PC-8671](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8671).** On a Dirichlet rectangle, for any location of the Aharonov–Bohm pole and any real flux, the counting function including eigenvalues at the threshold satisfies

$$
N_{\le}(E)< |\Omega| E/(4\pi),\qquad E>0.
$$

Integration gives the requested Riesz bounds at all positive orders. The result also covers multiple poles on a common interior line parallel to a short side. For a right triangle there is a consequence for a pole on a specific segment, described in §5 of the [proof](paper.md). The general-domain question remains open here.

## Method and verification

Cut the rectangle through the pole and gauge away the potential on both sides. Opposite Robin boundary terms cancel on the original functions. Averaging the resulting upper bounds over a single symmetric Robin parameter controls the rounding errors from both pieces. This yields a scalar inequality in the scaled short side. The [proof](paper.md) treats its infinite tail analytically and specifies the two finite integer computations.

In this directory run

~~~sh
python3 -I verify.py
~~~

[verify.py](verify.py) uses only the Python standard library. It encloses a one-dimensional integral and proves strict inequalities on 4,578 closed intervals covering the entire remaining range. See the [recorded output](check_output.txt) and the [work and audit log](log.md). The catalogue specifies expert review. There is no official checking program for this problem.

## Relation to previous results

- The [constant-field counterexamples](https://arxiv.org/abs/0710.1078) and the [one-flux estimates](https://arxiv.org/abs/0710.1089) concern different magnetic potentials. The cut used here requires a removable gauge on each open piece.
- Earlier sharp counting results treat the [disk with centered flux](https://arxiv.org/abs/2311.14072) and [concentric annuli](https://arxiv.org/abs/2610.27707).
- The [sharp Berezin–Li–Yau inequality](https://arxiv.org/abs/2610.40223) handles moments of order at least one for general bounded planar domains. The contribution here is at the counting level, including the orders below one, for the stated geometries.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) selected this approach, searched the literature, developed the proof, wrote and ran the interval certificate and drafted the materials. No independent human verification is claimed. See the [license](LICENSE.md).
