:layout: book
:type: la
:language: la
:title: §§ 19–24
:subtitle: Problema Inversum et Aequatio Cubica Laterum
:canonical_id: §§ 19–24
:breadcrumb_title: §§ 19–24
:order: 3
:folios: 0013, 0014, 0015, 0016
:page: 114–117
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _euler-03-la:

§§ 19–24
========

.. rst-class:: latin-source

19\. Quo nunc has formulas ad maiorem simplicitatem reuocemus, ponamus :math:`4pq - p^3 - 8r = 4s` vt sit :math:`4AA = ps` et :math:`4q = pp + \frac{8r}{p} + \frac{4s}{p}` ; tum vero faciamus :

.. math::

   \frac{rr}{ps} = R, \quad \frac{r}{p} = Q \quad \text{et} \quad pp = P

ita vt :math:`P, Q, R` sint quantitates duas dimensiones involuentes. Quoniam igitur hinc est :math:`\frac{-s}{p} = \frac{QQ}{R}` [*sic*; lege :math:`\frac{s}{p} = \frac{QQ}{R}`] erit :math:`p = \sqrt{P}` ; :math:`q = \frac{1}{4}P + 2Q + \frac{QQ}{R}`, et :math:`r = Q\sqrt{P}`, atque :math:`4AA = \frac{PQQ}{R}` et interualla nostra ita exprimentur :

.. math::

   \begin{aligned}
   \text{I.} \quad & EF^2 = R - \frac{2}{9}P + \frac{16}{9}Q + \frac{8QQ}{9R} \\
   \text{II.} \quad & EG^2 = R - \frac{1}{4}P + 2Q + \frac{3QQ}{R} \\
   \text{III.} \quad & EH^2 = \frac{9}{4}R - \frac{1}{2}P + 4Q + \frac{2QQ}{R} \\
   \text{IV.} \quad & FG^2 = +\frac{1}{36}P - \frac{8}{9}Q + \frac{5QQ}{9R} \\
   \text{V.} \quad & FH^2 = \frac{1}{4}R - \frac{1}{18}P + \frac{4}{9}Q + \frac{2QQ}{9R} \\
   \text{VI.} \quad & GH^2 = \frac{1}{4}R - Q.
   \end{aligned}

20\. Cum igitur horum quatuor punctorum terna nisi capiantur haec tria :math:`E, F` et :math:`H` iam contineant determinationem quarti , vnicum resultat problema, quod ita se habet.

.. rubric:: Problema.

.. picture:: 0024.g5.svg
   :alt: Tab. II, Fig. 5 — Quatuor puncta E, F, G, H cum segmentis GH = f, FH = g, FG = h
   :caption: **Tab. II, Fig. 5 (§ 20):** Datis positione punctis :g:`E <0024.g5:E>`, :g:`F <0024.g5:F>`, :g:`G <0024.g5:G>`, :g:`H <0024.g5:H>` cum segmentis :g:`GH <0024.g5:/ G H />` :math:`= f`, :g:`FH <0024.g5:/ F H />` :math:`= g`, :g:`FG <0024.g5:/ F G />` :math:`= h`, triangulum construere.

.. enunciation::

   [*in marg.:* Tab. II. Fig. 5.] *Datis positione his quatuor punctis in quolibet triangulo assignabilibus 1°. Intersectione perpendicularium ex singulis angulis in latera opposita ductarum* :g:`E <0024.g5:E>`, *2°. Centro grauitatis* :g:`F <0024.g5:F>`, *3°. Centro circuli inscripti* :g:`G <0024.g5:G>` *et 4° centro circuli circumscripti* :g:`H <0024.g5:H>`; *construere triangulum.*

Quod problema ex hactenus erutis horum punctorum affectionibus satis concinne resoluere licebit.

.. rubric:: Solutio.

21\. Cum positio horum quatuor punctorum per eorum distantias detur , vocemus :

.. math::

   GH = f, \quad FH = g \quad \text{et} \quad FG = h

nouimusque fore :math:`EF = 2g` et :math:`EH = 3g`, itemque

.. math::

   EG = \sqrt{(6gg + 3hh - 2ff)}.

Nunc igitur statim habemus has tres aequationes

.. math::

   \begin{aligned}
   \text{I.} \quad & ff = \frac{1}{4}R - Q \\
   \text{II.} \quad & gg = \frac{1}{4}R - \frac{1}{18}P + \frac{4}{9}Q + \frac{2QQ}{9R} \\
   \text{III.} \quad & hh = \frac{1}{36}P - \frac{8}{9}Q + \frac{6QQ}{9R} \quad [\text{*sic*; lege } \frac{5QQ}{9R}]
   \end{aligned}

ex quarum resolutione colligimus :

.. math::

   \begin{aligned}
   R &= \frac{4f^4}{3gg + 6hh - 2ff}; \quad Q = \frac{3ff(ff - gg - 2hh)}{3gg + 6hh - 2ff} \\
   \text{et } P &= \frac{27f^4}{3gg + 6hh - 2ff} - 12ff - 15gg + 6hh
   \end{aligned}

vnde fit :math:`\frac{QQ}{R} = \frac{9(ff - gg - 2hh)^2}{4(3gg + 6hh - 2ff)}`.

22\. His valoribus inuentis inuestigentur tres sequentes expressiones :

.. math::

   p = \sqrt{P}, \quad q = \frac{1}{4}P + 2Q + \frac{QQ}{R}, \quad \text{et} \quad r = Q\sqrt{P}

indeque formetur haec aequatio cubica :

.. math::

   z^3 - pzz + qz - r = 0

cuius tres radices dabunt tria latera trianguli quaesiti , quo pacto eius constructio facillima habetur.

.. rubric:: Exemplum.

23\. Sumtis lateribus trianguli :math:`a = 5`, :math:`b = 6` et :math:`c = 7`, vt sit area :math:`A = 6\sqrt{6}`, inde colliguntur distantiae quaternorum punctorum :

.. math::

   EF^2 = \frac{155}{72}; \quad EG^2 = \frac{11}{8}; \quad EH^2 = \frac{155}{32}; \quad FG^2 = \frac{1}{9}; \quad FH^2 = \frac{155}{288}; \quad GH^2 = \frac{35}{32}

.. picture:: 0024.g6.svg
   :alt: Tab. II, Fig. 6 — Situs quatuor punctorum E, F, G, H pro exemplo a = 5, b = 6, c = 7
   :caption: **Tab. II, Fig. 6 (§ 23):** Situs quatuor punctorum :g:`E <0024.g6:E>`, :g:`F <0024.g6:F>`, :g:`G <0024.g6:G>`, :g:`H <0024.g6:H>` pro triangulo :math:`(a, b, c) = (5, 6, 7)`.

[*in marg.:* Tab. II. Fig. 6.] vnde situs horum punctorum talis prodit vti in fig. 6. repraesentatur. Cum igitur habeamus :

.. math::

   ff = \frac{35}{32}; \quad gg = \frac{155}{288} \quad \text{et} \quad hh = \frac{1}{9}

videamus num solutio inuenta ad triangulum assumtum perducat.

24\. Hinc autem fit :math:`3gg + 6hh - 2ff = \frac{3}{32}`, tum vero :math:`ff - gg - 2hh = \frac{1}{3}`; :math:`4ff + 5gg - 2hh = \frac{219}{32}`; colligitur

.. math::

   R = \frac{1225}{24}; \quad Q = \frac{35}{3}; \quad P = 324 \quad \text{et} \quad \frac{QQ}{R} = \frac{24}{9} = \frac{8}{3}

vnde nanciscimur :

.. math::

   p = \sqrt{P} = 18; \quad q = 107 \quad \text{et} \quad r = \frac{35}{3} \cdot 18 = 5 \cdot 6 \cdot 7 = 210

et aequatio cubica hinc oritur :

.. math::

   z^3 - 18zz + 107z - 210 = 0

cuius tres radices manifesto sunt :math:`5, 6, 7` quae sunt ipsa tria latera trianguli satisfacientis.
