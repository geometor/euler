:layout: book
:type: notes
:canonical_id: §§ 19–24 (Notes)
:breadcrumb_title: Notes
:order: 3
:folios: 0013, 0014, 0015, 0016
:page: 114–117
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _euler-03-notes:

=========================================================================
Critical & Symbolic Notes — §§ 19–24: Inverse Reconstruction Cubic
=========================================================================

.. rubric:: Algebraic Mechanism of Q² Cancellation & 1767 Folio Notes

1. Two Typographical Details in §§ 19–21 (pp. 114–116)
------------------------------------------------------

* **p. 114, § 19, penult. line**: The folio prints ``Quoniam igitur hinc est -s/p = QQ/R``; since :math:`R = \frac{r^2}{ps}` and :math:`Q = \frac{r}{p}`, we have :math:`\frac{Q^2}{R} = \frac{r^2/p^2}{r^2/(ps)} = +\frac{s}{p}` (as Euler immediately uses in :math:`q = \frac{1}{4}P + 2Q + \frac{Q^2}{R}`).
* **p. 116, § 21, Eq. III**: The folio prints ``hh = 1/36 P - 8/9 Q + 6 QQ / (9 R)`` (`6` pro `5`), whereas on the facing page 115 (§ 19 IV) Euler correctly printed ``+ 5 QQ / (9 R)``. Euler's solved rational expressions for :math:`R, Q, P` immediately below Eq. III use the true coefficient ``5``: only ``5 · II - 2 · III`` eliminates :math:`\frac{Q^2}{R}` to produce the denominator :math:`3g^2 + 6h^2 - 2f^2`.

2. Perfect-Square Factorization of 3g² + 6h² − 2f² Under Collinearity
---------------------------------------------------------------------

Consider the denominator governing all three invariants :math:`R, Q, P` in **§ 21**:

.. math::

   \mathcal{D} = 3g^2 + 6h^2 - 2f^2 = 3FH^2 + 6FG^2 - 2GH^2.

Whenever the incenter :math:`G` lies on the Euler line so that :math:`g = f - h` (Euler's § 25), substituting :math:`g = f - h` into :math:`\mathcal{D}` yields an **exact square**:

.. math::

   3(f - h)^2 + 6h^2 - 2f^2 = f^2 - 6fh + 9h^2 = (f - 3h)^2 \ge 0.

Thus :math:`\mathcal{D}` vanishes only at the equilateral coalescence :math:`f = 3h` (where :math:`E, F, G, H` coincide), and for every non-equilateral collinear configuration :math:`P` factors up to the single quadratic radical :math:`\sqrt{3h(4f - 3h)}`, forcing a double root :math:`a = b` in Chapter IV (§§ 25–26).

3. Constructibility Barrier: Why Compass and Straightedge Cannot Construct (A, B, C)
------------------------------------------------------------------------------------

In **§ 22**, Euler remarks that once :math:`z^3 - pz^2 + qz - r = 0` is formed, its three roots give the sides :math:`(a, b, c)`. Over a general rational configuration of centers :math:`(E, F, G, H)`, this cubic is **irreducible over** :math:`\mathbb{Q}(f, g, h)` with three distinct positive real roots (:term:`casus irreducibilis <casus-irreducibilis>`). By Wantzel's theorem (1837), reconstructing :math:`\triangle ABC` from :math:`(E, F, G, H)` in general requires **angle trisection** (or conic intersections) and is impossible by Euclidean ruler and compass alone—a fact already recognized empirically by :person:`Euler <euler>` in **§ 34** (p. 123)!

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Primary source witness: Leonhard Euler, *Solutio facilis problematum quorumdam geometricorum difficillimorum* (Eneström **E325**), *Novi Commentarii Academiae Scientiarum Imperialis Petropolitanae*, Tom. XI pro Anno MDCCLXV (Petropoli: Typis Academiae Scientiarum, 1767), pp. 103–123, p. 571 *Index*, **Tab. II, Fig. 1–9** (Internet Archive ``novicommentariac11impe``).

.. list-table::
   :header-rows: 1
   :widths: 12 10 24 54

   * - Folio
     - 1767 p.
     - Calibrated Assets
     - Witness Notes & Archival Links
   * - `0013 <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0013.png>`__
     - 114
     - —
     - § 18 Euler Line & Stewart law + mid-page unit-break to § 19 (`folio <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0013.rst>`__ · `notes <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0013.notes.rst>`__)
   * - `0014 <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0014.png>`__
     - 115
     - —
     - §§ 19–21 Problem statement & invariants P, Q, R (sig. P 2) (`folio <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0014.rst>`__ · `notes <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0014.notes.rst>`__)
   * - `0015 <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0015.png>`__
     - 116
     - —
     - §§ 21–23 Rational resolution, cubic & (5,6,7) benchmark (`folio <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0015.rst>`__ · `notes <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0015.notes.rst>`__)
   * - `0016 <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0016.png>`__
     - 117
     - —
     - §§ 23–24 (Fig. 6) + mid-page unit-break to § 25 (Fig. 7, sig. P 3) (`folio <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0016.rst>`__ · `notes <https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios/0016.notes.rst>`__)
