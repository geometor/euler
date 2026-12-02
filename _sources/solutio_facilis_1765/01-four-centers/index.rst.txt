:layout: book
:canonical_id: §§ 1–9
:breadcrumb_title: §§ 1–9
:order: 1
:folios: 0002, 0003, 0004, 0005, 0006
:page: 103–107
:tracks: English: index | Latin: la | Summary: summary | Notes: notes
:excerpt: Enumeration of the four classical triangle concurrency centers — orthocenter E, centroid F, incenter G, and circumcenter H — formulation of the inverse problem, and rational orthogonal coordinates on base AB = c (pp. 103–107, Tab. II Fig. 1–4).
:card_image: 0024.g1.svg
:media_style: vector

.. _euler-01-en:

======================================================================
The Four Classical Triangle Centers & Orthogonal Coordinates (§§ 1–9)
======================================================================

.. rubric:: Leonhard Euler — *An Easy Solution of Certain Very Difficult Geometric Problems* (1765/1767, pp. 103–107)

.. contents:: Sections in This Chapter
   :local:
   :depth: 2
   :backlinks: none

.. _euler-en-s1:

§ 1. Enumeration of the Four Notable Points of Any Triangle
-----------------------------------------------------------

In every triangle there are chiefly four points that are accustomed to be considered in Geometry:

1. The intersection of the three perpendiculars dropped from the several vertices upon the opposite sides [:term:`orthocenter <euler-line>` :math:`E = X(4)`].
2. The intersection of the three straight lines drawn from the several vertices bisecting the opposite sides; which point is at the same time the center of gravity of the triangle [centroid :math:`F = X(2)`].
3. The intersection of the three straight lines bisecting the several angles, upon which point falls the center of the circle inscribed in the triangle :just:`[IV. 4] <euclid:iv.4>` [incenter :g:`G <0024.g3:G>` = :math:`X(1)`].
4. The intersection of the three straight lines normal to the several sides and bisecting them, at which point is found the center of the circle circumscribed about the triangle :just:`[IV. 5] <euclid:iv.5>` [circumcenter :g:`H <0024.g4:H>` = :math:`X(3)`].

.. _euler-en-s2:

§ 2. The Four Inverse Triangle-Determination Problems
-----------------------------------------------------

From these four points, if any three whatever are given in position, it is evident that the triangle is determined therefrom, unless perchance those points coalesce into one—which happens in the equilateral triangle, in which case all equilateral triangles equally satisfy the problem.

Hence therefore four problems arise, according as each one of those four points is omitted for the determination of the triangle; and how these may be most conveniently resolved, I have undertaken to show here.

.. _euler-en-s3:

§ 3. Strategic Choice of Unknowns and Promise of Mutual Properties
------------------------------------------------------------------

That these problems, however, are most difficult to solve, anyone who attacks them will soon experience, since it can scarcely be perceived what sort of unknown quantities ought to be introduced into the calculation so as even to arrive at equations containing the solution. The whole business therefore reduces to a suitable choice of unknown quantities, wherein above all care must be taken lest we fall into most tedious and altogether inextricable calculations. Moreover, once all difficulties have been happily overcome, certain remarkable properties among those four points reveal themselves, the knowledge of which must be judged of no small importance in Geometry.

.. _euler-en-s4:

§ 4. Separation of the Four Diagrams (Tab. II, Fig. 1–4)
--------------------------------------------------------

Lest the figures be burdened by an excessive multitude of lines to be drawn in them, I exhibit the same triangle :g:`ABC <0024.g1:< A B C >>` four times (`Tab. II, Fig. 1, 2, 3, 4`):

* In the first (`Fig. 1`), the straight lines :g:`AM <0024.g1:/ A M />`, :g:`BN <0024.g1:/ B N />`, and :g:`CP <0024.g1:/ C P />` [printed :math:`CN` in the 1767 folio] are normal to the opposite sides, and I denote their intersection by the letter :g:`E <0024.g1:E>`, where the first point of those four which I have mentioned is situated.
* In the second figure (`Fig. 2`), the straight lines :g:`Aa <0024.g2:/ A a />`, :g:`Bb <0024.g2:/ B b />`, and :g:`Cc <0024.g2:/ C c />` bisect the opposite sides, whose intersection indicates the second point :g:`F <0024.g2:F>` of those four mentioned points, and the center of gravity of the triangle.
* In the third figure (`Fig. 3`), the straight lines :g:`Aα <0024.g3:/ A alpha />`, :g:`Bβ <0024.g3:/ B beta />`, :g:`Cγ <0024.g3:/ C gamma />` bisect the angles :g:`A <0024.g3:A>`, :g:`B <0024.g3:B>`, :g:`C <0024.g3:C>`, and their intersection :g:`G <0024.g3:G>` furnishes the third point mentioned above, namely the center of the inscribed circle.
* Finally, in the fourth figure (`Fig. 4`), from the midpoints :g:`S <0024.g4:S>`, :g:`T <0024.g4:T>`, :g:`V <0024.g4:V>` of the several sides there are erected perpendiculars :g:`SH <0024.g4:/ S H />`, :g:`TH <0024.g4:/ T H />`, and :g:`VH <0024.g4:/ V H />`, exhibiting by their intersection :g:`H <0024.g4:H>` the center of the circumscribed circle.

.. _euler-en-s5:

§ 5. Base Coordinates and Heron's Area Formula
----------------------------------------------

So that I may define the position of these four points more easily and subsequently compare them with one another, from each of them upon the side :math:`AB` assumed as base I drop the perpendiculars :math:`EP`, :math:`FQ`, :math:`GR`, and :math:`HS`—of which indeed the first and the fourth already occur in the construction itself. Next I call the three sides of the triangle:

.. math::

   AB = c, \qquad AC = b, \qquad \text{and} \qquad BC = a.

Furthermore, it is also fitting to bring the area of the triangle into the reckoning; let it be :math:`= \mathcal{A}`, and as is well known we shall have:

.. math::

   \mathcal{A}^2 = \frac{1}{16}(a + b + c)(a + b - c)(b + c - a)(c + a - b)

or

.. math::

   \mathcal{A}^2 = \frac{1}{16}\left(2a^2b^2 + 2a^2c^2 + 2b^2c^2 - a^4 - b^4 - c^4\right).

Hence therefore I investigate separately the position of each of these four points with respect to the base :math:`AB` in the following manner (`Tab. II, Fig. 1`).

.. _euler-en-s6:

§ 6. I. For the Intersection of the Perpendiculars E
----------------------------------------------------

.. picture:: 0024.g1.svg
   :alt: Tab. II, Fig. 1 — Triangle ABC with altitudes AM, BN, CP intersecting at orthocenter E
   :caption: **Tab. II, Fig. 1 (§§ 4–6):** Triangle :g:`ABC <0024.g1:< A B C >>` with altitudes :g:`AM <0024.g1:/ A M />`, :g:`BN <0024.g1:/ B N />`, :g:`CP <0024.g1:/ C P />` intersecting at orthocenter :g:`E <0024.g1:E>`.

First, from the *Elements* :just:`[II. 12] <euclid:ii.12>`, :just:`[II. 13] <euclid:ii.13>` it is established that:

.. math::

   AP = \frac{c^2 + b^2 - a^2}{2c}, \qquad \text{and in like manner} \qquad BM = \frac{a^2 + c^2 - b^2}{2a}.

Next, since :math:`\tfrac{1}{2} AM \cdot BC = \mathcal{A}`, we shall have :math:`AM = \frac{2\mathcal{A}}{a}`, whence the similarity of triangles :math:`ABM` and :math:`AEP` :just:`[VI. 4] <euclid:vi.4>` furnishes

.. math::

   AM : BM = AP : EP

and hence we obtain

.. math::

   EP = \frac{(c^2 + b^2 - a^2)(a^2 + c^2 - b^2)}{8c\mathcal{A}}.

Wherefore the position of point :g:`E <0024.g1:E>` with respect to the base :g:`AB <0024.g1:/ A B />` is so defined that:

.. math::

   AP = \frac{c^2 + b^2 - a^2}{2c} \qquad \text{and} \qquad PE = \frac{(c^2 + b^2 - a^2)(a^2 + c^2 - b^2)}{8c\mathcal{A}}.

.. _euler-en-s7:

§ 7. II. For the Center of Gravity F
------------------------------------

.. picture:: 0024.g2.svg
   :alt: Tab. II, Fig. 2 — Triangle ABC with medians Aa, Bb, Cc intersecting at centroid F, ordinate FQ, and dashed altitude CP
   :caption: **Tab. II, Fig. 2 (§§ 4, 7):** Medians :g:`Aa <0024.g2:/ A a />`, :g:`Bb <0024.g2:/ B b />`, :g:`Cc <0024.g2:/ C c />` meeting at centroid :g:`F <0024.g2:F>`, perpendicular :g:`FQ <0024.g2:/ F Q />`, and dashed altitude :g:`CP <0024.g2:/ C P />`.

Having dropped from angle :g:`C <0024.g2:C>` upon the base :g:`AB <0024.g2:/ A B />` the perpendicular :g:`CP <0024.g2:/ C P />` (`Tab. II, Fig. 2`), we have as before :math:`AP = \frac{c^2 + b^2 - a^2}{2c}` and :math:`CP = \frac{2\mathcal{A}}{c}`. Now from the elements of statics and geometry it is established that :math:`FQ = \tfrac{1}{3}CP = \frac{2\mathcal{A}}{3c}` and :math:`cQ = \tfrac{1}{3}cP` [where :g:`c <0024.g2:c>` denotes the midpoint of base :g:`AB <0024.g2:/ A B />`]. Since however :math:`Ac = \tfrac{1}{2}c`, we shall have :math:`cP = \frac{b^2 - a^2}{2c}`, and therefore :math:`cQ = \frac{b^2 - a^2}{6c}` [printed :math:`bc` in the 1767 folio], and consequently :math:`AQ = \frac{3c^2 + b^2 - a^2}{6c}`. On account of which the position of point :g:`F <0024.g2:F>` with respect to the base :g:`AB <0024.g2:/ A B />` is so defined that:

.. math::

   AQ = \frac{3c^2 + b^2 - a^2}{6c} \qquad \text{and} \qquad QF = \frac{2\mathcal{A}}{3c}.

.. _euler-en-s8:

§ 8. III. For the Center of the Inscribed Circle G
--------------------------------------------------

.. picture:: 0024.g3.svg
   :alt: Tab. II, Fig. 3 — Triangle ABC with internal angle bisectors Aα, Bβ, Cγ meeting at incenter G and inradius GR
   :caption: **Tab. II, Fig. 3 (§§ 4, 8):** Angle bisectors :g:`Aα <0024.g3:/ A alpha />`, :g:`Bβ <0024.g3:/ B beta />`, :g:`Cγ <0024.g3:/ C gamma />` meeting at incenter :g:`G <0024.g3:G>`, with perpendicular :g:`GR <0024.g3:/ G R />` onto base :g:`AB <0024.g3:/ A B />`.

Since :g:`GR <0024.g3:/ G R />` (`Fig. 3`) is the radius of the inscribed circle, :math:`\tfrac{1}{2}GR(a + b + c)` will be the area of the triangle :math:`= \mathcal{A}`, whence :math:`GR = \frac{2\mathcal{A}}{a + b + c}`. Next, setting the segment :g:`AR <0024.g3:/ A R />` :math:`= x`, if an equal portion is cut off from :g:`AC <0024.g3:/ A C />` starting from :g:`A <0024.g3:A>`, one will obtain there the point of tangency :just:`[III. 17] <euclid:iii.17>`, from which accordingly the point :g:`C <0024.g3:C>` stands at the interval :math:`= b - x`. Furthermore, since :math:`BR = c - x`, if from side :g:`BC <0024.g3:/ B C />` starting from :g:`B <0024.g3:B>` [printed :math:`A` in the 1767 folio] an equal interval :math:`c - x` is cut off, that side will there be touched by the circle, whence point :g:`C <0024.g3:C>` will stand from that point at the interval :math:`= a - c + x`; since by the nature of the circle this is equal to the former :math:`b - x`, we shall have :math:`x = \frac{c + b - a}{2}`. Wherefore this point :g:`G <0024.g3:G>` with respect to the base :g:`AB <0024.g3:/ A B />` is so defined that:

.. math::

   AR = \frac{c + b - a}{2} \qquad \text{and} \qquad RG = \frac{2\mathcal{A}}{a + b + c}.

.. _euler-en-s9:

§ 9. IV. For the Center of the Circumscribed Circle H
-----------------------------------------------------

.. picture:: 0024.g4.svg
   :alt: Tab. II, Fig. 4 — Triangle ABC with perpendicular bisectors SH, TH, VH meeting at circumcenter H, circumradius AH, and dashed altitudes AM, CP
   :caption: **Tab. II, Fig. 4 (§§ 4, 9):** Perpendicular bisectors :g:`SH <0024.g4:/ S H />`, :g:`TH <0024.g4:/ T H />`, :g:`VH <0024.g4:/ V H />` meeting at circumcenter :g:`H <0024.g4:H>`, with circumradius :g:`AH <0024.g4:/ A H />` and dashed altitudes :g:`AM <0024.g4:/ A M />`, :g:`CP <0024.g4:/ C P />`.

Here indeed (`Tab. II, Fig. 4`) we have immediately from the construction :g:`AS <0024.g4:/ A S />` :math:`= \tfrac{1}{2}c`. Next, having drawn from :g:`A <0024.g4:A>` upon :g:`BC <0024.g4:/ B C />` the perpendicular :g:`AM <0024.g4:/ A M />`, we shall have :math:`AM = \frac{2\mathcal{A}}{a}` and :math:`CM = \frac{a^2 + b^2 - c^2}{2a}`. Having joined the straight line :g:`AH <0024.g4:/ A H />`, however, from the nature of the circle :just:`[III. 20] <euclid:iii.20>` it is clear that angle :math:`AHS` will be equal to angle :math:`ACB`, and therefore triangle :math:`AHS` will be similar to triangle :math:`ACM` :just:`[VI. 4] <euclid:vi.4>`, whence we obtain:

.. math::

   AM : CM = AS : HS

and thus we collect :math:`HS = \frac{c(a^2 + b^2 - c^2)}{8\mathcal{A}}`. Wherefore the position of point :g:`H <0024.g4:H>` with respect to the base :g:`AB <0024.g4:/ A B />` is so defined that:

.. math::

   AS = \frac{1}{2}c \qquad \text{and} \qquad SH = \frac{c(a^2 + b^2 - c^2)}{8\mathcal{A}}.

.. toctree::
   :hidden:

   la
   summary
   notes
