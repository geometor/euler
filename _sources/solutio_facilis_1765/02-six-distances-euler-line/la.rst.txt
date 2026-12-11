:layout: book
:type: la
:language: la
:title: §§ 10–18
:subtitle: Sex Distantiae Mutuae et Recta Trium Punctorum
:canonical_id: §§ 10–18
:breadcrumb_title: §§ 10–18
:order: 2
:folios: 0006, 0007, 0008, 0009, 0010, 0011, 0012, 0013
:page: 107–114
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _euler-02-la:

§§ 10–18
========

.. rst-class:: latin-source

**10.** Hinc iam definire poterimus distantias inter haec quaterna puncta, si quidem in eadem figura exprimerentur, erit enim;

.. math::

   EF^2 &= (AP - AQ)^2 + (PE - QF)^2 \\
   EG^2 &= (AP - AR)^2 + (PE - RG)^2 \\
   EH^2 &= (AP - AS)^2 + (PE - SH)^3 \text{ [}\textit{sic}\text{; lege } (PE - SH)^2\text{]}

.. math::

   FG^2 &= (AQ - AR)^2 + (QF - RG)^2 \\
   FH^2 &= (AQ - AS)^2 + (QF - SH)^2 \\
   GH^2 &= (AR - AS)^2 + RG - SH)^2 \text{ [}\textit{sic}\text{; lege } (RG - SH)^2\text{]}.

Haec autem interualla ideo colligi oportet, quod si proponantur terna horum quatuor punctorum quaeque tanquam data, nihil aliud praeter eorum mutuas distantias pro cognito assumatur, vnde deinceps latera trianguli sint inuestiganda.

**11.** Hic autem imprimis est obseruandum distantias illas inter quatuor nostra puncta necessario ita exprimi debere, vt tria trianguli latera in expressiones aequaliter ingrediantur, cum nulli lateri prae reliquis respectu harum distantiarum vlla praerogatiua tribui queat. Quam ob causam latera trianguli sine vllo discrimine contemplaturus ponam:

.. math::

   a + b + c = p; \quad ab + ac + bc = q \quad \text{et} \quad abc = r

ita vt loco laterum iam istas ternas quantitates :math:`p`, :math:`q` et :math:`r` ad singula aeque relatas in calculum sim introducturus. Hinc cum sit:

.. math::

   aa + bb + cc &= pp - 2q; \quad aabb + aacc + bbcc = qq - 2pr \\
   a^4 + b^4 + c^4 &= p^4 - 4ppq + 2qq + 4pr

area :math:`A` ita exprimitur vt sit:

.. math::

   AA = \frac{1}{16}p(-p^3 + 4pq - 8r) = \frac{-p^4 + 4ppq - 3pr \text{ [}\textit{sic}\text{; lege } - 8pr\text{]}}{16}.

Hoc notato superiores sex distantias ad has nouas quantitates seorsim sum reuocaturus.

.. rubric:: I. *Inuestigatio distantiae punctorum* E *et* F.

**12.** Hic primo habemus [inter :g:`E <0024.g5:E>` et :g:`F <0024.g5:F>`]:

.. math::

   AP - AQ &= \frac{cc + bb - aa}{2c} - \frac{3cc - bb + aa}{6c} \text{ [}\textit{sic}\text{; lege } 3cc + bb - aa\text{]} = \frac{bb - aa}{3c} \\
   PE - QF &= \frac{(cc + bb - aa)(aa + cc - bb)}{8cA} - \frac{2A}{3c} \\
           &= \frac{3(cc + bb - aa)(aa + cc - bb) - 16AA}{24cA}

quae expressiones ad communem denominatorem reductae, fiunt:

.. math::

   AP - AQ &= \frac{(bb - aa)\sqrt{(2aabb + 2aacc + 2bbcc - a^4 - b^4 - c^4)}}{12cA} \\
   PE - QF &= \frac{2c^4 - a^4 - b^4 + 2aabb - bbcc - aacc}{12cA}

quarum quadrata addita praebent:

.. math::

   EF^2 = \frac{1}{16AA} \text{ [}\textit{sic}\text{; lege } 36AA\text{]}
   \left\{\begin{aligned}
   &+ a^6 + b^6 + c^6 \\
   &- a^4bb - aab^4 - a^4cc - aac^4 - b^4cc - bbc^4 \\
   &+ 3aabbcc
   \end{aligned}\right)

vbi vtque [*sic*; lege vtique] litterae :math:`a, b, c` aequaliter insunt. Est vero:

.. math::

   a^4bb + aab^4 + \text{etc.} &= ppqq - 2q^3 - 2p^3r + 4pqr - 3rr \\
   a^6 + b^6 + c^6 &= p^6 - 6p^4q + 9ppqq - 2q^3 + 6p^3r \\
                   &\quad - 12pqr - 3rr \text{ [}\textit{sic}\text{; lege } + 3rr\text{]}

ex quo obtinemus:

.. math::

   EF^2 = \frac{1}{36AA}(p^6 - 6p^4q + 8ppqq + 8p^3r - 16pqr + 9rr)

quae [*sic*; lege quam] expressionem ad hanc formam reducere licet:

.. math::

   EF^2 = \frac{rr}{4AA} = \text{ [}\textit{sic}\text{; lege } -\text{] } \frac{4}{9}(pp - 2q).

.. rubric:: II. *Inuestigatio distantiae punctorum* E *et* G.

**13.** Hic habemus [per segmentum :g:`EG <0024.g5:/ E G />`]:

.. math::

   AP - AR &= \frac{cc + bb - aa}{2c} - \frac{c - b + a}{2} \text{ [}\textit{sic}\text{; lege } c + b - a\text{]} = \frac{bb - bc - aa + ac}{2c} \\
   PE - RG &= \frac{(cc + bb - aa)(aa + cc - bb)}{8cA} - \frac{2A}{a + b + c} \quad \text{seu} \\
   PE - RG &= \frac{c^4 - a^4 - b^4 + 2aabb}{8cA} + \frac{p^3 - 4pq + 8r}{8A}

atque ad communem denominatorem reducendo:

.. math::

   AP - AR &= \frac{bb - bc - aa + ac) \text{ [}\textit{sic}\text{; lege } (bb - bc - aa + ac)\text{]}\sqrt{(2aabb + aacc \text{ [}\textit{sic}\text{; lege } + 2aacc\text{]} + 2bbcc - a^4 - b^4 - c^4)}}{8cA} \\
   PE - RG &= \frac{2c^4 - (a + b)c^3 - (a - b)^2 cc + (a + b)(a - b)^2 c - (aa - bb)^2}{8cA}

quorum quadratorum summa per :math:`4cc` diuisa ad hanc formam redit:

.. math::

   EG^2 = \frac{1}{16AA}
   \left\{\begin{aligned}
   &+ a^6 - a^6 b \text{ [}\textit{sic}\text{; lege } - a^5 b\text{]} - a^4bb + 3a^4bc - 2a^3bbc + 2a^3b^3 \\
   &+ b^6 - ab^5 - aab^4 + 3ab^4c - 2a^3bcc + 2a^3c^3 \\
   &+ c^6 - a^5c - a^4cc + 3abc^4 - 2aab^3c + 2b^3c^3 + 6aabbcc \\
   &\phantom{+ c^6} - ac^5 - aac^4 \phantom{+ 3abc^4} - 2ab^3cc \\
   &\phantom{+ c^6} - b^5c - b^4cc \phantom{+ 3abc^4} - 2aabc^3 \\
   &\phantom{+ c^6} - bc^5 - bbc^4 \phantom{+ 3abc^4} - 2abbc^3
   \end{aligned}\right)

Antequam hanc expressionem ad litteras :math:`p`, :math:`q` et :math:`r` reduco, obseruo esse:

.. math::

   EG^2 \begin{aligned} &+ aa - ab \\ &+ bb - ac \\ &+ cc - bc \end{aligned}
   &= \frac{abc}{4AA}
   \left\{\begin{aligned}
   &+ a^3 - aab + 3abc \\
   &+ b^3 - abb \\
   &+ c^3 - aac \\
   &\phantom{+ c^3} - acc \\
   &\phantom{+ c^3} - bbc \\
   &\phantom{+ c^3} - bcc
   \end{aligned}\right\} \\
   &= \frac{abc(aa + bb + cc - 2ab - 2ac - 2bc)(a + b + c)}{4AA} \\
   &\quad + \frac{9aabbcc}{4AA}.

Iam cum sit :math:`aa + bb + cc = pp - 2q` reductio est facilis, quippe prodit:

.. math::

   EG^2 + pp - 3q = \frac{pr(pp - 4q) + 9rr}{4AA}

sicque haec distantia ita definitur vt sit:

.. math::

   EG^2 = \frac{r(p^3 - 4pq + 9r)}{4AA} - pp + 3q = \frac{rr}{4AA} - \frac{4r}{p} - pp + 3q.

.. rubric:: III. *Inuestigatio distantiae punctorum* E *et* H.

**14.** Cum hic sit [inter :g:`E <0024.g5:E>` et :g:`H <0024.g5:H>`]:

.. math::

   AP - AS &= \frac{cc + bb - aa}{2c} - \frac{1}{2}c \\
   PE - SH &= \frac{(cc + bb - aa)(aa + cc - bb)}{8cA} - \frac{c(aa + bb - ce \text{ [}\textit{sic}\text{; lege } cc\text{]})}{8A}

habebimus:

.. math::

   AP - AS = \frac{bb - aa}{2c} \quad \text{et} \quad PE - SH = \frac{2c^4 - (aa + bb)cc - (aa - bb)^2}{8cA}

et quadratis addendis diuisione facta per :math:`4cc` obtinetur:

.. math::

   EH^2 = \frac{1}{16AA}
   \left\{\begin{aligned}
   &+ a^6 - a^4bb - aac^4 + 3aabbcc \\
   &+ b^6 - a^4cc - b^4cc \\
   &+ c^6 - aab^4 - bbc^4
   \end{aligned}\right\}

quae ob :math:`16AA = -a^4 - b^4 - c^4 + 2aabb + 2aac6 \text{ [}\textit{sic}\text{; lege } 2aacc\text{]} + bbcc` reducitur ad hanc formam:

.. math::

   EH^2 = \frac{9aabbcc}{16AA} - aa - bb - cc

vbi substitutio facile conficitur, resultat enim:

.. math::

   EH^2 = \frac{9rr}{16AA} - pp + 2q.

.. rubric:: IV. *Inuestigatio distantiae punctorum* F *et* G.

**15.** Ex formulis supra inuentis habemus hic [per segmentum :g:`FG <0024.g5:/ F G />`]:

.. math::

   AQ - AR &= \frac{3cc + bb - aa}{6c} - \frac{c - b + a}{2} \text{ [}\textit{sic}\text{; lege } c + b - a\text{]} = \frac{3(a - b)c - aa + bb}{6c} \\
   GF - RG \text{ [}\textit{sic}\text{; lege } QF - RG\text{]} &= \frac{2A}{3c} - \frac{2A}{a + b + c} = \frac{2A(a + b - 2c)}{3c(a + b + c)}

quorum quadratorum summa reducitur ad hanc formam:

.. math::

   FG^2 = \frac{1}{9(a + b + c)^2}
   \left\{\begin{aligned}
   &- a^4 + a^3b + 4aabb - 5abcc \\
   &- b^4 + ab^3 + 4aacc - 5abbc \\
   &- c^4 + a^3c + 4bbcc - 5aabc \\
   &\phantom{- c^4} + ac^3 \\
   &\phantom{- c^4} + b^3c \\
   &\phantom{- c^4} + bc^3.
   \end{aligned}\right\}

Cum nunc sit:

.. math::

   a^4 + b^4 + c^4 &= p^4 - 4ppq + 2qq + 4pr \\
   aabb + aacc + bbcc &= qq - 2pr \\
   a^3b + ab^3 + a^3c + ac^3 + b^3c + bc^3 &= ppq - 2qq - pr \\
   abcc + abbc + aabc &= pr

expressio inuenta hanc induit formam:

.. math::

   FG^2 = \frac{1}{9pp}(-p^4 + 5ppq - 18pr) = \frac{-p^3 + 5pq - 18r}{9p}

.. rubric:: V. *Inuestigatio distantiae punctorum* F *et* H.

**16.** Pro hoc casu habemus [inter :g:`F <0024.g5:F>` et :g:`H <0024.g5:H>`]:

.. math::

   AQ - AS &= \frac{3cc + bb - aa}{6c} - \frac{1}{2}c = \frac{bb - aa}{6c} \\
   QF - SH &= \frac{2A}{3c} - \frac{c(aa + bb - cc)}{8A} = \frac{2c^4 - (aa + bb)cc - (aa - bb)^2}{24cA}

Quodsi has formulas cum casu primo comparemus, deprehendimus esse:

.. math::

   AQ - AS = \frac{1}{2}(AP - AQ) \quad \text{et} \quad QF - SH = \frac{1}{2}(PE - QF)

vnde manifestum est fore :math:`FH = \frac{1}{2}EF` ideoque :math:`FH^2 = \frac{rr}{16AA} - \frac{1}{9}(pp - 2q)`.

.. rubric:: VI. *Inuestigatio distantiae punctorum* G *et* H.

**17.** Pro hoc casu postremo habetur [per segmentum :g:`GH <0024.g5:/ G H />`]:

.. math::

   AR - AS &= \frac{c + b - a}{2} - \frac{1}{2}c = \frac{b - a}{2} \\
   RG - SH &= \frac{2A}{a + b + c} - \frac{c(aa + bb - cc)}{8A} = \frac{(a + b)c^3 + (aa + bb)cc - (a + b)(aa + bb)c - (aa - bb)^2}{8(a + b + c)A}

quarum binarum formularum quadrata si addantur reperitur sequens expressio:

.. math::

   GH^2 = \frac{abc}{16(a + b + c)^2 AA}
   \left\{\begin{aligned}
   &+ a^5 + a^4 b + ab^4 + abc^3 - 2a^3 bb - 2aab^3 \\
   &+ b^5 + a^4 c + ac^4 + ab^3 c - 2a^3 cc - 2aac^3 \\
   &+ c^5 + b^4 c + bc^4 + a^3 bc - 2b^3 cc - 2bbc^3
   \end{aligned}\right\}

quae per :math:`a + b + c` reducta abit in hanc:

.. math::

   GH^2 = \frac{abc}{16(a + b + c)AA}
   \left\{\begin{aligned}
   &+ a^4 + aabc - 2aabb \\
   &+ b^4 + abbc - 2aacc \\
   &+ c^4 + abcc - 2bbcc
   \end{aligned}\right\}

vnde facta substitutione colligitur

.. math::

   GH^2 &= \frac{r}{16pAA}(p^4 - 4ppq + 9pr) - \text{ [}\textit{sic}\text{; lege } =\text{] } \frac{r(p^3 - 4pq + 9r)}{16AA} \\
   \text{seu} \quad GH^2 &= \frac{rr}{16AA} - \frac{r}{p}.

18\. En ergo sub vno conspectu quadrata sex horum interuallorum :

.. math::

   \begin{aligned}
   \text{I.} \quad & EF^2 = \frac{rr}{4AA} - \frac{4}{9}(pp - 2q) \\
   \text{II.} \quad & EG^2 = \frac{rr}{4AA} - pp + 3q - \frac{4r}{p} \\
   \text{III.} \quad & EH^2 = \frac{9rr}{16AA} - pp + - 2q \quad [\text{*sic*; lege } + 2q] \\
   \text{IV.} \quad & FG^2 = -\frac{1}{9}pp + \frac{5}{9}q - \frac{2r}{p} \\
   \text{V.} \quad & FH^2 = \frac{rr}{16AA} - \frac{1}{9}(pp - 2q) \\
   \text{VI.} \quad & GH^2 = \frac{rr}{16AA} - \frac{r}{p}
   \end{aligned}

.. picture:: 0024.g5.svg
   :alt: Tab. II, Fig. 5 — Puncta E, F, H in directum sita (EF = 2FH) et triangulum EGH
   :caption: **Tab. II, Fig. 5 (§ 18):** Puncta :g:`E <0024.g5:E>`, :g:`F <0024.g5:F>`, :g:`H <0024.g5:H>` in recta :g:`EH <0024.g5:/ E H />` sita (:math:`EF = 2FH`) vna cum centro circuli inscripti :g:`G <0024.g5:G>`.

[*in marg.:* Tab. II. Fig. 5.] vbi euidens est, esse :math:`EH = \frac{3}{2}EF` et :math:`FH = \frac{1}{2}EF`, sicque punctum :g:`H <0024.g5:H>` per puncta :g:`E <0024.g5:E>`, :g:`F <0024.g5:F>` sponte determinatur, scilicet si tria puncta :g:`E <0024.g5:E>`, :g:`F <0024.g5:F>`, :g:`G <0024.g5:G>` forment triangulum :g:`EFG <0024.g5:< E F G >>` tum quartum punctum :g:`H <0024.g5:H>` ita in recta :g:`EF <0024.g5:/ E F />` producta erit situm vt sit :g:`FH <0024.g5:/ F H />` :math:`= \frac{1}{2}` :g:`EF <0024.g5:/ E F />` ideoque :g:`EH <0024.g5:/ E H />` :math:`= \frac{3}{2}` :g:`EF <0024.g5:/ E F />`. Hinc vero deducitur :math:`4GH^2 + 2EG^2 = 3EF^2 + 6FG^2`, quod cum valoribus inventis apprime congruit.
