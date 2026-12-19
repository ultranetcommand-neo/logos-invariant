#let title = "Minority-preserving paths in spin ice and a sharp two-step bound"
#set document(title:title,author:"Matthew Scott Gibson",keywords:("spin ice","diamond lattice","monopole motion","honeycomb lattice","hitting time","minority spin"))
#let ink=rgb("112f49")
#let body=rgb("1a2c39")
#let teal=rgb("00695e")
#let gray=rgb("445e71")
#let linecolor=rgb("bbced3")
#let sans="Inter"
#let tiny(s)=text(font:sans,size:8.6pt,fill:gray,s)
#let cap(s)=text(font:sans,size:8.8pt,weight:"bold",fill:teal,tracking:0.8pt,s)
#let rule=line(length:100%,stroke:0.7pt+linecolor)
#let url="https://github.com/ultranetcommand-neo/logos-invariant/tree/main/research/spin-ice"
#set page(paper:"a4",margin:(top:60pt,bottom:57pt,left:56pt,right:56pt),header-ascent:30%,footer-descent:30%,
  header:[#cap[THE LOGOS INVARIANT] #h(1fr) #tiny[Spin ice #h(5pt) / #h(5pt) Research preprint #h(5pt) / #h(5pt) 18 December 2026] #v(-2pt) #rule],
  footer:[#rule #v(-2pt) #tiny[Matthew Scott Gibson #h(6pt) / #h(6pt) Minority-preserving paths in spin ice] #h(1fr) #context tiny[ #counter(page).display() #h(3pt) / #h(3pt) #counter(page).final().first() ]])
#set text(font:"Libertinus Serif",size:12pt,fill:body,lang:"en")
#set par(leading:0.62em,spacing:0.81em,justify:true)
#show math.equation.where(block:true):set block(above:8pt,below:8pt)
#show link:set text(fill:teal)
#show strong:set text(fill:ink)
#show raw:set text(size:0.88em)
#let head(n,s)=block(width:100%,above:0pt,below:13pt)[#cap(n) #v(-1pt) #text(weight:"bold",size:22.8pt,fill:ink,s)]
#let sub(s)=block(above:12pt,below:5pt,text(font:sans,weight:"bold",size:11.1pt,fill:teal,s))
#let theorem(s)=block(above:11pt,below:11pt,width:100%,inset:(x:12pt,y:9pt),fill:rgb("edf6f3"),stroke:(left:2.2pt+teal),s)
#let caption(s)=block(above:5.7pt,below:10pt)[#set par(leading:4pt,justify:false)
 #text(font:sans,size:9.1pt,fill:gray,s)]
#let panel(file,desc,s)=block(above:10pt,below:10pt)[#image(file+".svg",width:100%,alt:desc)#caption(s)]
#let tab(cols,..cells)=block(above:9pt,below:8pt)[
  #set text(font:sans,size:9.3pt)
  #set par(justify:false,leading:3pt)
  #show table.cell.where(y:0):set text(weight:"bold",fill:white)
  #table(columns:cols, align:(x,y)=>if x==0 {left+horizon} else {right+horizon},
    fill:(x,y)=>if y==0 {ink} else if calc.odd(y) {rgb("edf3f6")} else {white},
    inset:(x:7pt,y:5.7pt),stroke:none,..cells)
]
#let cite(s)=text(fill:teal)[\[#s\]]
#let doi(id)=link("https://doi.org/"+id)[doi:#id]
#set heading(numbering:none)
#show heading.where(level:1):it=>text(size:26pt,weight:"bold",fill:ink,it.body)
#heading(level:1)[Minority-preserving paths in spin ice \ and a sharp two-step bound]
#v(2pt)
#text(size:13pt,weight:"bold")[Matthew Scott Gibson] #h(7pt) #tiny[Crimson Symphony Media LLC]
#v(-5pt)
#tiny[#link("https://orcid.org/0009-0001-4167-201X")[ORCID 0009-0001-4167-201X] #h(7pt) / #h(7pt) #link("https://www.mattgibson.net")[mattgibson.net] #h(1fr) #link(url)[Code, data and verification]]
#v(6pt)
#cap[ABSTRACT]

At a unit defect in spin ice, three spins point into a tetrahedron and one points out, or vice versa. How far must a defect travel before it can change the label of its minority spin? For single-spin translations on the diamond lattice, we prove that moves preserving the label shift the root of a fixed tree. If one hexagon through the root in the corresponding honeycomb layer is otherwise neutral, a switching move is available after at most two preserving hops. An infinite configuration attains two. We also embed all $3^9$ labelled local patterns with neutral first and second shells into 256-spin periodic systems. Exactly one pattern requires both hops. When the rest of the layer is neutral, a walker choosing uniformly among preserving moves before the first opportunity needs at most three hops on average. A pinned charge within the layer can change this mean while leaving the shortest-route bound intact.

#sub[1. The event we count]
In strained spin ice, a monopole can move on a honeycomb layer without changing its type #cite[1]. In a different model, local transverse fields separate hops into two classes #cite[2, 3]. Both settings distinguish whether a move preserves the minority label. This gives a geometric question that can be answered before choosing physical rates.

Represent each spin by an arrow on a diamond bond joining two tetrahedron centers. Label the four bond directions $0,1,2,3$ consistently at both ends. At a site $v$ let $q(v)$ be the number of inward arrows minus two. A neutral site obeys the ice rule $q=0$. A unit defect has $q=+1$ or $-1$. Its *minority label* $m$ is the direction of its lone outward or inward arrow, respectively.

A legal translation reverses a majority spin shared with a neutral neighbor. This transfers the unit charge and leaves the old site neutral. Fix one mobile charge. All other charges remain pinned. Exclude pair creation, annihilation and any additional spin updates. A hop *preserves* $m$ if the new minority label equals the old one. Otherwise it *switches*. A preserving hop can change the direction of travel.

#panel("rings","Three hexagons with a switch available at zero, one or two hops.")[*Figure 1.* From the dark vertex, follow solid green edges. The dashed orange edge is the available switching move. Its endpoint is a diamond. The distance $D$ counts only the preceding preserving hops.]

Define $D$ as the minimum length of a preserving walk to a site with a legal switch, with $D=infinity$ if no such site exists. The switch itself is excluded. The result controls access to a choice. A walker can pass up that choice or backtrack many times.

#pagebreak()
#head[02   /   ROUTE GEOMETRY][The defect changes the root of a tree]

Write the diamond lattice as $A(x), B(x)$ for $x in ZZ^3$. Bond $j$ joins $A(x)$ to $B(x+e_j)$, where $e_0=0$ and $e_1,e_2,e_3$ are unit coordinate steps. Relabel so that $m=0$. Removing the label-0 bonds leaves honeycomb layers. In layer $h$, the coordinates of an $A$ site sum to $h$ and those of a $B$ site sum to $h+1$. Each elementary hexagon uses all three remaining labels twice.

#theorem[*Lemma 1 (fixed tree).* For a positive defect, keep the root and every neutral site in its layer whose label-0 spin points outward. Take the induced graph on these sites using the three remaining bond labels. The root component $T$ is a tree. The preserving configurations reachable from the initial state correspond one-to-one to the vertices of $T$.]

*Proof.* Orient every edge between retained sites opposite to its spin. The root has indegree zero. Each retained neutral site has at most one incoming edge, since one of its two outward spins is the deleted label. On any finite connected subgraph containing the root, the indegrees sum to at most the number of vertices minus one. A cycle in $T$ together with a path to the root would violate this bound. Consequently $T$ is a tree, even when infinite, and every edge points away from the root.

At the root, every edge of $T$ allows a preserving move. A hop on that edge leaves the old root neutral, with label 0 still outward. The new root inherits the same minority label. Only the traversed edge changes direction. Thus the same tree is rooted at the new site. Any finite walk cancels its backtracking flips in pairs and gives the unique state obtained on the simple path between the two roots. A move to an omitted neutral site changes the label. Reversing all spins gives the negative case. #sym.square.stroked

#theorem[*Theorem 2 (shortest route).* If a simple cycle of length $2k$ in the layer passes through the defect and its other vertices are neutral, then $D<=k-1$. In particular, an intact elementary hexagon gives $D<=2$.]

*Proof.* The cycle cannot be wholly retained, by Lemma 1. Walk toward a nearest omitted vertex along the cycle. The shorter arc takes at most $k$ edges. All but the last are preserving. The final edge leads to an omitted neutral site and therefore offers a switch. #sym.square.stroked

#sub[An isolated opposite pair]
In the bulk, the three elementary hexagons through a vertex have only that vertex in common. One other pinned charge can spoil at most two of them. Hence the bound applies wherever an isolated pair starts, including at neighboring sites when annihilation is forbidden. Several pins, a boundary or a small periodic quotient can require a separate check of the cycle hypothesis.

#sub[Why independent bond deletion misses a constraint]
Lu et al. #cite[1] describe restricted motion on a honeycomb lattice with effective bond filling $1/3$. Independent occupation at this value would open all six bonds of a specified hexagon with probability $1/729$. The corresponding cycle through the mobile root is impossible in $T$. This local constraint leaves open the large-scale transport question.

#pagebreak()
#head[03   /   SHARPNESS][A configuration that requires both hops]
#sub[An infinite construction]
Place a positive defect at $A(0)$ in layer zero. Direct every in-layer spin toward the endpoint with smaller $ell^1$ norm of its coordinate vector. On any such bond the norms differ by exactly one. Each nonzero $A(x)$ has one or two negative coordinates, precisely its outward in-layer labels. Each $B(x)$ has one or two positive coordinates, again its outward labels. Set the label-0 spins to make these sites neutral. At the origin all three in-layer spins point inward, so choose label 0 outward. Each prescribed label-0 bond leaves the layer.

To extend to all other layers, orient labels 2 and 3 toward opposite sublattices. Each exterior site now has one inward and one outward spin on these labels. Continue each prescribed label-0 arrow along the alternating 0,1 chain into the exterior, giving one inward and one outward spin there as well. Indeed, for fixed second and third coordinates each chain traverses the layers monotonically in one direction. Removing its layer-zero sites leaves two rays, each with one prescribed boundary arrow. To add an opposite partner, reverse a semi-infinite directed zigzag of labels 2 and 3 ending at a distant $A$ site in another layer. Only its endpoint loses an inward arrow.

For distinct $i,j,k in {1,2,3}$, both $B(e_i)$ and $A(e_i-e_j)$ have one outward in-layer spin. Their label 0 points outward. Thus no switch is available initially or after any single preserving hop. At $B(e_i-e_j+e_k)$ two in-layer spins point outward. The hop on $k$ changes the minority to $i$, proving $D=2$. Alternating $i,j$ forever instead follows a preserving ray, since each new site has only one outward in-layer spin. Even a nonbacktracking walk need never take a switch.

#panel("witness","A labelled 13-vertex tree on a periodic honeycomb layer, with two preserving edges and a final switching edge.")[*Figure 2.* A finite example on a periodic lattice of side 4. Dark circles lack a switch, green circles have one. The orange diamond lies outside the tree. Both dashed edges reach it. Coordinates are reduced modulo 4.]

#sub[An explicit finite witness]
Use a $4 times 4 times 4$ array of primitive cells with $A(0,0,0)$ positive and $B(2,2,2)$ negative. Give the four inward bits at $A(a,b,c)$ positions $4(16a+4b+c)+j$ in one integer. A set bit points into $A$. The following 64 hexadecimal digits, most significant first, determine Figure 2.

#align(center,text(size:10.8pt,fill:ink,raw("35663666366c36c63ca3336336533533c6aa633363336933a3aa63336a33953e")))

The seven-bond separation follows because at least six coordinate changes are needed and the sublattices require odd distance. The labels $1,3,1,3,2,0,2$ attain seven. The partner lies in a different layer. Section 7 describes the independent checks.

#pagebreak()
#head[04   /   FIRST PASSAGE][When the walker chooses at random]
Suppose now that every site in this ordinary honeycomb layer other than the mobile charge is neutral. This stronger hypothesis allows us to convert availability into a stopping-time calculation. The same proof works in periodic layers with the local hexagons and incidences used below intact.

For a root location $v in T$, call $v$ *enabled* if it offers a switching translation, and *blocked* otherwise. Every blocked site has all three neighbors in $T$. Let $H$ be the subgraph induced in $T$ by the blocked vertices. Stop the walk as soon as its root is enabled, before making any switch.

#theorem[*Proposition 3.* Every component of $H$ is a path, possibly a single vertex, a ray or a doubly infinite path, or a star with three leaves.]

*Proof.* Acyclicity follows from Lemma 1. Suppose $x$ has three neighbors in $H$ and one of them, $y$, has a further neighbor $z$ in $H$. The two edges $x y, y z$ determine a hexagon $x,y,z,u,v,w$. Since $z$ is blocked, $u$ is in $T$. Since $w$ is another neighbor of $x$, it is blocked by hypothesis and $v$ belongs to $T$ as well. All six vertices would lie in $T$, a contradiction. Thus every degree-three vertex in $H$ has only leaves as neighbors. The components left over have maximum degree two. #sym.square.stroked

#panel("blocked","A path, a three-leaf star, and an example with one pinned neighbor.")[*Figure 3.* Dark vertices show the blocked subgraph. Edges to enabled sites are suppressed. In the right panel the orange diamond is a pin, which removes a move and changes the holding time.]

#sub[The sharp mean]
Let $N$ count the hops until the first enabled root. At a blocked root choose each of the three preserving edges with probability $1/3$. On a path the conditional probability of reaching an enabled site on the next hop is at least $1/3$. Thus $Pr(N>n)<=(2/3)^n$ and $EE N<=3$. On a star, write $C$ and $L$ for the expected hop counts at its center and any leaf. The first step gives
$ C=1+L, quad L=1+C/3, quad "hence" quad C=3, quad L=2. $
The example in Figure 2 starts at a star center, so the upper bound is sharp. Each two-hop attempt from that center ends at an enabled site with probability $2/3$, or returns to the center with probability $1/3$. In particular $Pr(N=2k)=2/3^k$ for integers $k>=1$.

#theorem[*Corollary 4.* Give each permitted preserving edge an independent exponential clock of rate $s>0$. For time $tau$ to the first enabled root, $EE tau= EE N/(3s)<=1/s$. Each visited blocked site has total rate $3s$. This calculation stops at availability. A rate for taking the switching move would require a further assumption.]

#pagebreak()
#head[05   /   A PIN IN THE LAYER][A switch can be close and still take time]
Put a single opposite charge in the layer and keep it fixed. A bond to that site is unavailable, even when a flip would annihilate the pair. The shortest route still satisfies Theorem 2 in the bulk. The holding rate at a blocked site beside the pin, however, drops from $3s$ to $2s$.

Let $t_v=s EE_v tau$ and let $d_v$ count the permitted moves at a blocked root $v$. Each of the $d_v$ moves preserves the label. First-step analysis gives the dimensionless equation
$ d_v t_v - sum_(w tilde v) t_w = 1, quad t_w=0 " at enabled sites." $
Here the sum runs over permitted neighbors. It excludes the pin.

#sub[Two finite counterexamples to the full-layer mean]
Place the charges at $A(0,0,0)$ and $B(1,0,0)$ in periodic arrays of side $L$. The spin words in #raw("verification/pin.py") specify two complete configurations. Both have $D=2$. For $L=3$, the root has two blocked neighbors, each with two enabled exits and a return edge. The scaled means $x$ at the root and $y$ at either neighbor obey $x=1/2+y$ and $y=(1+x)/3$. Thus $x=5/4$.

#panel("pin","Eleven blocked sites with integers giving scaled means multiplied by 106, from 89 at two leaves to 213 at the root.")[*Figure 4.* The $L=5$ example. Each number is $106 t_v$. The orange site is the mobile root. It and the two far ends of the horizontal path touch the pin and have degree two in the permitted graph. All other sites have degree three. Edges to enabled sites are omitted.]

For $L=5$ the blocked component has eleven vertices. One can verify the values in Figure 4 by substitution. At the root $2(213)-2(160)=106$, while at either branch $3(161)-160-128-89=106$. The resulting mean is $213/(106 s)$, more than twice the neutral-layer bound. We use this example as a lower bound on the worst case with one pin.

#sub[A uniform upper bound for one pin in the bulk]
Call a blocked site interior if all its permitted neighbors are blocked, and boundary otherwise. Every neighbor $y$ of an interior site $x$ is a boundary site. To see this, take a hexagon through $x y$ avoiding the pin. One exists since the two incident faces share only that edge and its endpoints. The two ring neighbors of $x$ are blocked. Thus both sites two steps away along the ring belong to $T$. The opposite site must be omitted to avoid closing a cycle. Both distance-two sites are enabled, so $y$ has an enabled neighbor.

Set $u=5/2$ on interior sites, $u=2$ on boundary sites and $u=0$ on enabled sites. At interior sites $d_v u_v-sum_(w tilde v)u_w>=d_v/2>=1$. At boundary sites the same expression is at least $2d_v-(d_v-1)5/2>=1$. Iterating the first-step inequality bounds the mean time up to any finite number of jumps. Monotone convergence gives $EE_v tau<=5/(2s)$. This estimate leaves a gap to the example.

#pagebreak()
#head[06   /   LOCAL FIELD][The minority label and the marked edge]
The routing proof uses only arrows. To connect the same test to the local magnetic field, fix outward axes $u_i=v_i/sqrt(3)$ at the source and $-u_i$ at the other end of the shared spin. Take the $v_i$ in order to be $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$. For an inward bit string $x$, put $p=sum_i x_i v_i$ and $q=sum_i x_i-2$. In a common label frame the magnetic moment in units of one spin is $-2p/sqrt(3)$. The dot products $v_i dot v_j=4 delta_(i j)-1$ give
$ norm(p)^2+q^2=4, quad x_i=(2+q+v_i dot p)/4. $

#panel("shadow","Left, a projected four-cube. Right, the same state graph projected onto the coordinates of the magnetic moment.")[*Figure 5.* Single flips connect the 16 vertices of a four-cube. The moment projection sends six neutral states to green axial points and eight single defects to orange cube corners. The two double defects coincide at the purple center. Charge resolves this ambiguity.]

#sub[Compare the two neutral words]
For a hop over label $k$, compare the source’s post-hop neutral word with the destination’s pre-hop neutral word. In both, the shared bit agrees. With $f_i$ the four standard basis vectors, the difference is $delta=x_"source"^"after"-x_"target"^"before"=q(f_(m')-f_m)$, where $m'$ is the new minority. For a positive charge, the neutral source word has zeros at $m$ and $k$. The neutral destination initially has zeros at $m'$ and $k$. Spin reversal gives the negative case.

Use the additive grade $g(S)=sum_(i in S)delta_i$ from the marked-edge construction #cite[4]. Sum the squared changes from each triangular face $F$ to each of its edges $e$. Each omitted label occurs three times, so
$ Q=sum_F sum_(e subset F, abs(e)=2)(g(F)-g(e))^2=3sum_i delta_i^2=6 space bold(1)_[m'!=m]. $
Comparing each site to itself before and after the same flip gives a total of six for every hop. That temporal comparison cannot distinguish the two classes.

#sub[Six nearest dipoles]
Use $B_0=mu_0 mu/(4 pi r_"nn"^3)$ for moment $mu$ and nearest-spin spacing $r_"nn"$. The inversion pair on label $i!=k$ has combined moment $-2 delta_i u_i$ in spin units. For $w_i=(u_i-u_k)/sqrt(8/3)$ the dipole tensor gives $(3w_i w_i^top-I)u_i=(u_i-3u_k)/2$. Since $sum_i delta_i=delta_k=0$, the field is transverse and satisfies
$ b=B/B_0=-sum_i delta_i u_i, quad norm(b)^2=4/3 sum_i delta_i^2=4/9 Q. $
This recovers the ideal local split #cite[2]. A tunneling rate requires additional physics.

#pagebreak()
#head[07   /   COMPUTATIONAL CHECKS][Which cases require two hops?]
Fix the positive root and $m=0$. Include its three in-layer neighbors and six distinct second neighbors. The ten sites form a tree with nine internal bonds in this patch. All bonds incident to the sites, including label 0, give $4(10)-9=31$ spins. Require the nine nonroot sites to be neutral. Given its parent bond, each site has three choices for the remaining spins. This gives $3^9=19,683$ distinct labelled assignments.

A child reached along a preserving path initially has its parent spin outward. Exactly one choice makes its other outward spin label 0. Blocking all three first moves from switching thus leaves $3^6$ patterns. Requiring all six second moves also to preserve the label leaves just one. For the last pattern, the three opposite vertices of the hexagons must be omitted. If those sites are neutral, each offers a switch from distance two.

#tab((2.3fr,1fr,1.1fr),[Minimum preserving hops],[Count],[Calculation],
[0 · Already enabled],[18,954],[$3^9-3^6$],
[1 · A first neighbor is enabled],[728],[$3^6-1$],
[2 · Both hops are needed],[1],[$1$])
#caption[*Table 1.* Each labelled patch is counted once. Equal weight on patches does not account for the number or energy of their extensions.]

#sub[Global feasibility and independent verification]
For each patch, match each unassigned bond to an unfilled inward slot at one endpoint. Set the required inward counts to three at the root, one at $B(2,2,2)$ and two elsewhere on the side-4 lattice. Every patch admits a full matching. The archive gives one 256-spin completion per patch. A direct breadth-first search flips bonds and checks the resulting labels. A second implementation reconstructs all local words from hexadecimal digits and indexes the nine choices by same-sense partners of the parent spins. Both recover Table 1. We also checked the unique sharp pattern under all six orders of the three nonzero directions and tested the explicit Figure 2 configuration under label permutations, sublattice interchange and spin reversal.

#sub[Field controls]
Across a fixed bond, two charge signs and three possibilities for each minority give 18 legal cases. Six preserve the label. Following the 25-spin geometry in #cite[2], attach six tetrahedra, each with three new spins. Classify at half the ideal high amplitude, $sqrt(8/3)/2$ in units of $B_0$.

#tab((1.8fr,.65fr,1.25fr,1.75fr,1fr),
  [Outer spins],[Score],[Cases],[Transverse range],[Errors],
  [Six neutral sites],[0],[4,374],[0.000 – 0.645],[0],
  [Six neutral sites],[6],[8,748],[1.617 – 2.874],[0],
  [Unrestricted],[0],[1,572,864],[0.000 – 1.903],[388,440],
  [Unrestricted],[6],[3,145,728],[0.078 – 3.520],[91,056])
#caption[*Table 2.* Errors are disagreements with the six-neighbor class. The neutral shell uses $3^6$ completions for each central case. The unrestricted shell uses all $2^18$ and allows additional defects. The constrained ranges remain separated. Neither count supplies a bulk error probability.]

#pagebreak()
#head[08   /   DISCUSSION][What the bound tells us about spin ice]
The geometric result is a restriction on the allowed paths of a single defect. It explains how a switch can be nearby even when motion with a fixed label is strongly constrained. A long preserving walk and a short route to a switch can coexist in the same spin configuration.

#sub[Relation to earlier work]
Lu et al. #cite[1, Sec. IV A and Fig. 5] describe zero-energy motion of type-1B monopoles under positive strain. In their case the minority lies along the strain axis. Preserving that label is the same geometric rule used here. Their thermal cost of a type change differs from the transverse-field mechanism studied in #cite[2, 3]. The two-step result assigns no energy to a switch.

Our indegree argument is a form of flux counting related to the discrete Gauss law for kagome charge clusters in #cite[5]. Stern et al. #cite[6] use a tree approximation for a different choice of allowed motion. Here the tree is exact for the preserving channel because each hop simply changes its root. The incidence formula in Section 6 uses the grade in #cite[4] and requires no extremal result about higher-dimensional simplices.

#sub[Checks on interpretation]
In a conventional periodic cell with 16 spins we enumerate all 65,536 states. There are 90 neutral states and 2,784 states with one opposite pair. Moving either sign gives 13,824 directed translations, 4,608 preserving and 9,216 switching. Fixing the negative charge yields 1,120 isolated preserving states, 384 trees of size three and 128 of size four. This cell has short periodic loops. Its counts are a control on the move rule.

The field calculation is sensitive to the geometry of the four axes. Stretching the third coordinate by 10% and renormalizing the axes leaves inversion cancellation intact, but changes the high amplitude from 1.633 to 1.359–1.544. Permuting two unshared labels on one side reduces the number of correct field classifications from 18 to 10. A three-cycle gives six. Longer-range fields and background updates require separate tests. A physical experiment would need to resolve local spin configurations and the choices they offer.

#sub[Reproducibility]
The #link(url)[Logos Invariant repository] contains the manuscript source, spin words, checks and controls. From #raw("research/spin-ice") run #raw("python verify.py") with Python 3.11 or later. Add #raw("--full") with NumPy and SciPy to regenerate the fields and all global completions. All results here are analytical or computational.

#sub[References]
#{
set text(size:10.15pt)
set par(leading:0.46em,spacing:0.61em,justify:false,hanging-indent:16pt)
[\[1\] Z. Lu, R. Schäfer, J. N. Hallén and C. R. Laumann. #link("https://doi.org/10.1103/PhysRevB.110.184421")[\[111\]-strained spin ice: Localization of thermodynamically deconfined monopoles]. _Phys. Rev. B_ *110*, 184421 (2024).

\[2\] B. Tomasello, C. Castelnovo, R. Moessner and J. Quintanilla. #link("https://doi.org/10.1103/PhysRevLett.123.067204")[Correlated Quantum Tunneling of Monopoles in Spin Ice]. _Phys. Rev. Lett._ *123*, 067204 (2019). #link("https://arxiv.org/pdf/1810.11469#page=10")[Supplementary Fig. 3].

\[3\] J. N. Hallén, S. A. Grigera, D. A. Tennant, C. Castelnovo and R. Moessner. #link("https://doi.org/10.1126/science.add1644")[Dynamical fractal and anomalous noise in a clean magnetic crystal]. _Science_ *378* (2022).

\[4\] M. S. Gibson. #link("https://doi.org/10.5281/zenodo.25403810")[A marked edge in the 12-simplex]. Zenodo (2026). #doi("10.5281/zenodo.25403810").

\[5\] T. Mizoguchi, L. D. C. Jaubert and M. Udagawa. #link("https://doi.org/10.1103/PhysRevLett.119.077207")[Clustering of Topological Charges in a Kagome Classical Spin Liquid]. _Phys. Rev. Lett._ *119*, 077207 (2017). Eq. (4) and #link("https://arxiv.org/pdf/1702.03794#page=6")[Supplemental Material, Sec. C.1].

\[6\] M. Stern, C. Castelnovo, R. Moessner, V. Oganesyan and S. Gopalakrishnan. #link("https://doi.org/10.1103/PhysRevB.104.115114")[Quantum percolation of monopole paths and the response of quantum spin ice]. _Phys. Rev. B_ *104*, 115114 (2021). Appendix A.]
}
#v(4pt)
#caption[*Disclosure.* OpenAI’s ChatGPT assisted with proof development, code, checks, figures and drafting. This preprint has not undergone independent peer review. The implementations check each other within the same project.]
