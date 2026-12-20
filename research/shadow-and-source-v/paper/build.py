"""Generate the illustrated preprint. Install reportlab==4.4.10."""
from pathlib import Path
import json
from fractions import Fraction
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Flowable

H=Path(__file__).resolve().parents[1]
fonts=H.parent/'shadow-and-source/paper/fonts'
for name,file in [('Inter','Inter_400Regular.ttf'),('InterBold','Inter_700Bold.ttf'),('Lora','Lora_400Regular.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(fonts/file)))
pdfmetrics.registerFontFamily('Inter',normal='Inter',bold='InterBold')
ink=colors.HexColor('#142a31'); teal=colors.HexColor('#087f83'); gold=colors.HexColor('#C29143'); pale=colors.HexColor('#eaf4f3'); red=colors.HexColor('#bb5358'); muted=colors.HexColor('#536971')
styles={
    'title':ParagraphStyle('title',fontName='Lora',fontSize=32,leading=38,textColor=ink,spaceAfter=12),
    'h':ParagraphStyle('h',fontName='Lora',fontSize=20,leading=26,textColor=ink,spaceBefore=6,spaceAfter=8),
    'p':ParagraphStyle('p',fontName='Inter',fontSize=10,leading=15,textColor=ink,spaceAfter=9),
    'small':ParagraphStyle('small',fontName='Inter',fontSize=8.4,leading=12,textColor=muted,spaceAfter=7),
    'cell':ParagraphStyle('cell',fontName='Inter',fontSize=8.8,leading=12,textColor=ink),
    'eq':ParagraphStyle('eq',fontName='InterBold',fontSize=13,leading=19,textColor=teal,alignment=TA_CENTER,spaceBefore=5,spaceAfter=12)
}
story=[]
def p(x,s='p'):story.append(Paragraph(x,styles[s]))
def h(x):p(x,'h')
def table(rows,widths):
    data=[[Paragraph(str(t),styles['cell']) for t in r] for r in rows]
    t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#d9e9e8')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f4f8f7')]),('VALIGN',(0,0),(-1,-1),'TOP'),('BOTTOMPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,0),.6,teal)]))
    story.append(t);story.append(Spacer(1,10))

class Fiber(Flowable):
    def __init__(self):
        super().__init__(); self.width=478; self.height=166
    def draw(self):
        c=self.canv;c.setFillColor(pale);c.roundRect(0,0,478,166,9,fill=1,stroke=0)
        c.setFont('InterBold',10);c.setFillColor(ink);c.drawString(14,143,'Same observation, different answers');c.drawString(258,143,'Refine with a distinguishing bit')
        c.setStrokeColor(muted)
        c.roundRect(14,25,200,100,9,fill=0,stroke=1)
        for i in range(16):
            c.setFillColor(teal if i%4 else red);c.circle(35+(i%6)*29,103-(i//6)*27,5,fill=1,stroke=0)
        c.setStrokeColor(gold);c.setLineWidth(2);c.line(224,76,248,76);c.line(241,82,248,76);c.line(241,70,248,76)
        for j,(label,col,num) in enumerate([('True',teal,12),('False',red,4)]):
            y=76-j*50;c.setFillColor(colors.white);c.roundRect(258,y,205,43,6,fill=1,stroke=0);c.setFillColor(col);c.setFont('InterBold',10);c.drawString(268,y+27,label)
            for i in range(num):c.circle(330+(i%6)*20,y+28-(i//6)*16,4,fill=1,stroke=0)
        c.setFillColor(muted);c.setFont('Inter',8);c.drawString(14,10,'Schematic only. The target can be known even while many source states remain.')

class Bars(Flowable):
    def __init__(self):
        super().__init__(); self.width=478; self.height=199
    def draw(self):
        c=self.canv;c.setFillColor(pale);c.roundRect(0,0,478,199,8,fill=1,stroke=0)
        vals=[('Global Huffman / cap 15',1.141733720),('Global / cap 5',1.404865478),('Local adaptive / cap 5',514/147),('Local adaptive / cap 6',503/147),('Static local / cap 6',6)]
        c.setFont('InterBold',10);c.setFillColor(ink);c.drawString(14,178,'Mean binary recovery queries')
        for k,(label,v) in enumerate(vals):
            y=151-k*28;c.setFont('Inter',9);c.setFillColor(ink);c.drawString(14,y,label)
            c.setFillColor(teal if k<2 else gold);c.roundRect(200,y-3,230*v/6,13,3,fill=1,stroke=0)
            c.setFillColor(ink);c.setFont('InterBold',9);c.drawRightString(464,y,f'{v:.3f}')
        c.setFont('Inter',8);c.setFillColor(muted);c.drawString(14,14,'Shannon entropy: 0.604438 bits/trial (not a single-trial query count).')

def page():story.append(PageBreak())
p('CRIMSON UNIVERSITY  /  LOGOS INVARIANT  /  RESEARCH PREPRINT V','small')
p('The Shadow and the Source V','title')
p('Minimum Sufficient Evidence and the Cost of Reconstruction','h')
p('Matthew Scott Gibson · Crimson Symphony Media LLC<br/>20 December 2026 · AI-assisted research and verification','small')
h('Abstract')
p('Projection, translation and summarization can preserve observations while discarding relationships needed to justify a conclusion. We formalize the task-relative test using factorization through an observation map, quantify the cost of distinguishing remaining answers, and replay exact examples in geometry, music, language, physics and statistical inference. The same criterion gives a proposed four-state verification contract for Crimson OS. We separate established mathematical principles, new finite calculations, and untested operational hypotheses.')
p('I(x₁) = I(x₂)  ⇒  Q(x₁) = Q(x₂)','eq')
story.append(Fiber());story.append(Spacer(1,10))
p('Given a nonempty observation fiber, a claim is resolved precisely when every compatible source agrees on its answer. Independent evidence can separate the relevant alternatives without reconstructing the full source.')
p('Repository: <link href="https://github.com/ultranetcommand-neo/logos-invariant">github.com/ultranetcommand-neo/logos-invariant</link> · Theorems, exact CSV ledger, independent finite solver and archived receipt replay.','small')
page()
h('1. Sufficiency and impossibility')
p('<b>Factorization.</b> Let X be the permitted state space, I:X→Y the observation, Q:X→Z the target and M the allowed deterministic follow-up measurements. For y in I(X), let F(y)={x : I(x)=y}. Q is constant on each such fiber if and only if Q=q∘I for a unique q on I(X). Proof: define q(y)=Q(x) for any x in F(y). Constancy guarantees independence from representative; composition proves the converse. For a finite distribution of full support, equivalently H(Q|I)=0. Without full support, entropy establishes the statement only almost surely.')
p('<b>Witness certificate.</b> If x₁ and x₂ match all available readings and disagree on the target, every adaptive transcript is identical on them by induction over its questions. Exact recovery is impossible with those measurements. For finite X, if every disagreeing pair has a separating measurement, a finite static sufficient set exists by selecting one per pair. Noise, time-varying states and sensor trust must be incorporated into the state space.')
p('<b>Minimum questions.</b> A binary tree with depth d has at most 2ᵈ leaves. If r distinct target answers remain, ceil(log₂ r) ≤ d(adaptive) ≤ d(static). Unrestricted membership tests on the target attain the lower bound. For a finite family, optimal adaptive costs follow by minimizing over informative splits, using maximum child depth for worst case and the sum of weighted child costs plus the current mass for expected length. The included implementation independently computes both.')
table([['Compatible Boolean answers','Decision'],['True only','VERIFIED'],['False only','FAILED'],['True and false','UNDERDETERMINED'],['Empty state set','INCONSISTENT']], [305,173])
p('The empty case is checked first to prevent a vacuous proof. All conclusions are conditional on the completeness of the modeled state set and reliability of observations. A hash or self-reported success alone cannot establish an operational result.')
h('2. Historical foundations')
p('Shannon [1] studies a correction channel with capacity given by equivocation in the asymptotic setting. Landauer [2] characterizes logical irreversibility by a non-unique inverse. Wheeler [3] contrasts the fixed-word and surprise versions of Twenty Questions. Our finite proofs do not assume any physical interpretation. Projection need not erase physical information if the underlying source is retained.')
page()
h('3. The cross-domain benchmark')
table([
['Domain and target','Common observation','Distinguishing evidence'],
['4×4×4 cube: connected?','Two grids, 37 points each; same four exact ray-count views','One origin occupancy bit; views alone cannot resolve.'],
['12D gold edge: dimension 12?','Five complete-layer models have six identical positions','Site 9 count: 11 vs 10. Full model still ambiguous at 10.'],
['Bach: which supplied score?','BWV 324 matches rhythm and pitch-class counts','One opening-voice distinction. Other 79 pairs already separate.'],
['Koine Greek: morphology','John 2:9 and Hebrews 6:5 both give five “tasted” labels','Singular flag separates two parses in known panel.'],
['Five-layer order: direction','Exact unordered jump lengths and anonymous readings','Sign of longest jump; 28/28 profiles resolve.'],
['IT³: growing paired motion?','Linearized even outputs miss 54 shared positions and velocities','No finite sequence of these outputs separates a growing mode from zero.'],
['Chains: specific link','6.565391×10⁵³ placements match the 81 flags','Two local bits, or one unrestricted target test.'],
['Chains: all links','16 possible lists among those placements','4 global / 5 adaptive local / 6 static local bits, worst case.'],
['Crimson OS: playback','Identical withheld receipts, different underlying fixtures','Independent output evidence and source identity under fixture contract.']
], [132,169,177])
p('These bounds are scoped to the explicit candidate sets and sensors. IT³ is a free-site linear perturbation model, not a theorem about all continuous field dynamics. In the Greek panel the singular flag resolves all 15 known rows with the annotated labels, but with NIV and NLT labels and that bit, leaving one verse out yields just five correct lookups and ten unknowns. This is closed-codebook identification, not general grammatical decoding.','small')
page()
h('4. Recovering the relationship')
p('The original statistical placement map collapses distinct qualifying chains into the same interval union. For 57 counted records, deleting the 2,701 + John 1:1 link leaves all 412 eligible verse sites and the earlier 87.43% model weight unchanged. An explicit alternative uses 15 + John 16:10. The coupled predicate requires creation markers on the added verse and cornerstone markers inside that same record’s interval.')
p('With the other books fixed at offset zero, seven John rotations preserve the original 81 indicators; only the original rotation retains the target chain. Across the joint 81-flag fiber there are 16 possible output lists. The specific chain survives in 19/147 of placements; 86.6638% have no qualifying chain. Two positive local refinements preserve the specific link while 8.485879×10⁵² placements and eight full lists remain.')
p('The reduced answer vector is (J·[p&gt;0], M, L·[p=2], T·[p=2]). Four binary increment flags and three Peter zones produce 48 weighted classes; all 16 outputs have positive mass. At the all-ones answer, changing any of five books can alter the result. Hence at least five local adaptive questions are needed in the worst case. A depth-five policy achieves it. A fixed set needs four increment questions plus two for Peter’s three classes. The target conjunction alone needs two local questions, with mean 8/7.')
h('5. The cost of reconstruction')
story.append(Bars());story.append(Spacer(1,9))
p('The globally optimal unrestricted Huffman mean is 37,951,657/33,240,375, but the deepest branch has 15 questions. A depth-four cap forces four questions for every list. At identical depth caps of five and six, the local means exceed global means by factors 2.49 and 2.98. The static local mean is six. Results derive from exact integer masses rather than a fit. No query ratio is a measured CPU, energy or human-workload ratio.')
page()
h('6. Engineering implications and future test')
p('A preserved task answer requires ceil(log₂ r) fixed-width bits with an agreed codebook, plus the actual cost of identity, provenance and authentication. Four mask bits suffice for the chain list; one for the specific link. An authenticated answer supplied from the source would require zero downstream reconstruction queries under this model. If sensors cannot separate a disagreement, no amount of processing the same receipt guarantees the answer. Storing more information can itself impose overhead.')
p('In the archived playback experiment a fixed synthetic listening objective is checked through transport, clock, calibrated independent digital activity, reference match and completion. Study V reclassifies 27 valid receipts correctly from 28 archived trials; one invalid interrupted fixture remains in the ledger. Four withheld receipts are identical across different underlying playback fixtures. The archived prototype uses three decisions. The four-state general specification is a proposed extension; this replay does not reacquire the audio or change Crimson OS.')
p('A future A/B test will compare lossy receipts against receipts with authenticated minimal target-sufficient evidence on paired, blinded workflows. Predeclare state families, ground truth, budgets and verdict policy. Measure upstream bytes, downstream calls and reads, model tokens, completion, false approvals, abstentions and human interventions, with paired uncertainty. A power study must independently measure and integrate energy on calibrated hardware. The conventional ideal reset bound kBT ln 2 is approximately 2.871 × 10⁻²¹ J for an equiprobable bit at 300 K. This is not an observed hardware cost.')
h('7. References and reproduction')
p('[1] C. E. Shannon (1948). A Mathematical Theory of Communication. Bell System Technical Journal 27, 379–423, 623–656. §12, Fig. 8, Theorem 10. <link href="https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf">Original paper</link>.','small')
p('[2] R. Landauer (1961). Irreversibility and Heat Generation in the Computing Process. IBM Journal of Research and Development 5(3), 183–191. §§3–4. <link href="https://doi.org/10.1147/rd.53.0183">doi:10.1147/rd.53.0183</link>.','small')
p('[3] J. A. Wheeler (1990). Information, Physics, Quantum: The Search for Links. In W. H. Zurek (ed.), Complexity, Entropy, and the Physics of Information, 309–336. <link href="https://scienceplusplus.org/visions/assets/Wheeler1989.pdf">Original chapter, pp. 315–317</link>. See also Wheeler (1983), <link href="https://heyredhat.github.io/refs/wheeler_law_without_law.pdf#page=22">Law Without Law, pp. 201–202</link> for the two games.','small')
p('[4] D. A. Huffman (1952). A Method for the Construction of Minimum-Redundancy Codes. Proceedings of the IRE 40(9), 1098–1101. <link href="https://doi.org/10.1109/JRPROC.1952.273898">doi:10.1109/JRPROC.1952.273898</link>.','small')
p('Run python -B research/shadow-and-source-v/verify.py and python -B verify.py from the repository root. The source code, model constraints, tables, exact counts, fuller theorem proofs, primary references and proposed Inspector General contract accompany this preprint. Self-published; the evidence does not establish authorship probabilities, a quantum interpretation, or physical or cognitive efficiency gains.','small')
def footer(c,doc):
    c.setStrokeColor(teal);c.setLineWidth(.8);c.line(67,43,545,43)
    c.setFont('Inter',8);c.setFillColor(muted);c.drawString(67,29,'THE SHADOW AND THE SOURCE  /  V');c.drawRightString(545,29,str(doc.page))
doc=SimpleDocTemplate(str(H/'The_Shadow_and_the_Source_V.pdf'),pagesize=letter,leftMargin=67,rightMargin=67,topMargin=44,bottomMargin=58,title='The Shadow and the Source V — Minimum Sufficient Evidence and the Cost of Reconstruction',author='Matthew Scott Gibson',invariant=True)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
