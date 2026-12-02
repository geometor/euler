:type: summary
:title: Solutio facilis (1765) — Treatise Summary
:layout: book
:folios: 0001, 0002, 0023, 0024
:tracks: English: index | Latin: title-la | Summary: summary

.. _solutio_facilis_1765-summary:

====================================================================
Summary — An Easy Solution of Certain Very Difficult Problems (E325)
====================================================================

.. rubric:: Analytical Overview of :person:`Leonhard Euler <euler>`'s 1765/1767 St. Petersburg Memoir (pp. 103–123, §§ 1–34)

:cite:`Solutio facilis problematum quorumdam geometricorum difficillimorum <euler_1765>` resolves the inverse problem of reconstructing a plane triangle :math:`\triangle ABC` from the positions of its four classical concurrency centers—orthocenter :math:`E = X(4)`, centroid :math:`F = X(2)`, incenter :math:`G = X(1)`, and circumcenter :math:`H = X(3)`—and uncovers the invariant architecture of modern triangle geometry along the way.

Architectural Arc of the Four Parts
-----------------------------------

1. **The Four Classical Centers & Base Coordinates (§§ 1–9, pp. 103–107)** — :ref:`English <euler-01-en>` · :ref:`Summary <euler-01-summary>`

   Euler formulates four inverse problems (one for each omitted center) and projects :math:`E, F, G, H` orthogonally onto base :math:`AB = c`, obtaining purely rational coordinates in the side lengths :math:`(a, b, c)` and triangle area :math:`\mathcal{A}`.

2. **Symmetric Polynomials, Six Mutual Quadrances & the Euler Line (§§ 10–18, pp. 107–114)** — :ref:`English <euler-02-en>` · :ref:`Summary <euler-02-summary>`

   Because the mutual distances among the four centers treat :math:`a, b, c` identically, Euler changes basis to the :term:`elementary symmetric polynomials <symmetric-polynomials>` :math:`p = a + b + c`, :math:`q = ab + ac + bc`, and :math:`r = abc`, recasting Heron's formula as :math:`16\mathcal{A}^2 = -p^4 + 4p^2q - 8pr`. Computing all six squared distances (:term:`quadrance <quadrance>` formulas I–VI, § 18) reveals three landmark results:

   - **The Euler Line (§§ 16, 18)**: :math:`E, F, H` are always collinear with :math:`EF : FH = 2 : 1` (:math:`EH = \frac{3}{2}EF`), reducing the four inverse problems to a single three-parameter configuration.
   - **Euler's Incenter–Circumcenter Theorem (§ 17, VI)**: :math:`GH^2 = R^2 - 2Rr_{\text{in}}`, implying :math:`R \ge 2r_{\text{in}}`.
   - **Stewart's Collinearity Constraint (§ 18)**: :math:`4GH^2 + 2EG^2 = 3EF^2 + 6FG^2`.

3. **Inverse Reconstruction & the Side-Length Cubic (§§ 19–24, pp. 114–118)** — :ref:`English <euler-03-en>` · :ref:`Summary <euler-03-summary>`

   Introducing homogeneous degree-2 invariants :math:`P = p^2`, :math:`Q = r/p`, and :math:`R = r^2/(4\mathcal{A}^2)` cancels the quadratic :math:`Q^2` term identically, expressing :math:`(R, Q, P)` as rational functions of :math:`(f^2, g^2, h^2) = (GH^2, FH^2, FG^2)`. A single square root :math:`p = \sqrt{P}` yields Viète's side-length cubic :math:`z^3 - pz^2 + qz - r = 0`, verified on Euler's :math:`(5, 6, 7)` benchmark (:math:`z^3 - 18z^2 + 107z - 210 = 0`).

4. **Collinear Degeneracy, Reducible 60° Family & Casus Irreducibilis (§§ 25–34, pp. 117–123)** — :ref:`English <euler-04-en>` · :ref:`Summary <euler-04-summary>`

   Euler proves that :math:`G` lies on the :term:`Euler Line <euler-line>` if and only if :math:`\triangle ABC` is isosceles, recasts the general problem symmetrically in :math:`(e, f, k) = (EG, GH, EH)` with positivity *diorismos* bounds, isolates the compass-constructible family :math:`EG = GH` (forcing a :math:`60^\circ` angle and factoring the cubic), and concludes in § 34 that the generic configuration falls in the :term:`casus irreducibilis <casus-irreducibilis>`, solvable by trigonometric angle trisection.
