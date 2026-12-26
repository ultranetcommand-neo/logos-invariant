#!/usr/bin/env python3
"""Create SGI-004 Rev A board from the exported KiCad XML netlist.
Run with system Python containing KiCad pcbnew (tested 10.0.8).
"""
import math, pathlib, xml.etree.ElementTree as ET
import pcbnew as p
from generate_schematic import uid, root
D=pathlib.Path(__file__).resolve().parent
B=p.BOARD()
B.SetCopperLayerCount(2)
title=B.GetTitleBlock(); title.SetTitle("SGI-004 passive capacitor-bus prototype"); title.SetRevision("A"); title.SetDate("2026-12-25"); title.SetCompany("Crimson University"); B.SetTitleBlock(title)
S=B.GetDesignSettings()
S.m_MinClearance=p.FromMM(.20)
S.m_TrackMinWidth=p.FromMM(.25)
S.m_CopperEdgeClearance=p.FromMM(.40)
S.m_ViasMinSize=p.FromMM(.60)
S.m_ViasMinAnnularWidth=p.FromMM(.15)
S.m_HoleClearance=p.FromMM(.25)
V=p.VECTOR2I
def xy(x,y): return V(p.FromMM(x),p.FromMM(y))
def local(i,x,y):
    t=2*math.pi*i/13; return xy(100+math.cos(t)*x-math.sin(t)*y,100+math.sin(t)*x+math.cos(t)*y)
def edge(x,y):return xy(100+x,100+y)
netlist=ET.parse(D/'checks/netlist.xml')
nets={}
pinmap={}
for net in netlist.findall('./nets/net'):
    name=net.get('name'); nn=p.NETINFO_ITEM(B,name); B.Add(nn); nets[name]=nn
    for pin in net.findall('node'): pinmap[(pin.get('ref'),pin.get('pin'))]=nn
components={c.get('ref'):c for c in netlist.findall('./components/comp')}
pads={}
def place(ref,pos,angle,refpos=None):
    c=components[ref]; lib,name=c.findtext('footprint').split(':')
    f=p.FootprintLoad(str(D/'SGI004.pretty') if lib=='SGI004' else f'/usr/share/kicad/footprints/{lib}.pretty',name)
    if f is None: raise RuntimeError(ref)
    f.SetFPIDAsString(f'{lib}:{name}')
    f.SetReference(ref); f.SetValue(c.findtext('value'))
    f.SetPosition(pos); f.SetOrientationDegrees(angle)
    path=p.KIID_PATH(); path.push_back(p.KIID(root)); path.push_back(p.KIID(c.findtext('tstamps')))
    f.SetPath(path)
    f.Reference().SetVisible(False)
    f.Value().SetVisible(False)
    if ref.startswith('TP'):
        f.SetAttributes(f.GetAttributes() | p.FP_EXCLUDE_FROM_POS_FILES)
    B.Add(f)
    for a in f.Pads():
        a.SetNet(pinmap[(ref,a.GetNumber())]); pads[ref,a.GetNumber()]=a.GetPosition()
    return f
def tr(a,b,net,width=.35):
    if a==b: return
    t=p.PCB_TRACK(B); t.SetStart(a); t.SetEnd(b); t.SetWidth(p.FromMM(width)); t.SetLayer(p.F_Cu); t.SetNet(nets[net]); B.Add(t)
def chain(points,net,width=.35):
    for a,b in zip(points,points[1:]):tr(a,b,net,width)
def via(a):
    v=p.PCB_VIA(B); v.SetPosition(a); v.SetWidth(p.FromMM(.65)); v.SetDrill(p.FromMM(.30)); v.SetViaType(p.VIATYPE_THROUGH); v.SetLayerPair(p.F_Cu,p.B_Cu); v.SetNet(nets['/GND']); B.Add(v)
def ground(a,b):
    tr(a,b,'/GND'); via(b)
def silk(s,pos,ang=0,size=.8):
    t=p.PCB_TEXT(B); t.SetText(s); t.SetPosition(pos); t.SetTextSize(xy(size,size)); t.SetTextThickness(p.FromMM(.12)); t.SetTextAngleDegrees(ang); t.SetLayer(p.F_SilkS); B.Add(t)
def readable(ang):
    while ang>180:ang-=360
    while ang<-180:ang+=360
    if ang>90:ang-=180
    if ang<-90:ang+=180
    return ang
ring=[local(i,4.5,0) for i in range(13)]
for a,b in zip(ring,ring[1:]+ring[:1]):tr(a,b,'/BUS',.45)
for i in range(13):
    n=i+1; ang=round(-360*i/13,3); pp=lambda x,y:local(i,x,y)
    cn=f'C{n}'; cc=f'C{n+13}'; ll=f'L{n}'; tp=f'TP{n}'; tg=f'TP{n+13}'; sig=f'/N{n:02d}'
    place(cc,pp(10,0),ang); place(ll,pp(19,-2.5),ang); place(cn,pp(19,2.5),ang)
    place(tp,pp(24,0),ang); place(tg,pp(27.6,0),ang)
    tr(ring[i],pads[cc,'1'],'/BUS',.45)
    chain([pads[cc,'2'],pp(14.5,0),pads[tp,'1']],sig)
    chain([pp(14.5,0),pp(16.2,-2.5),pads[ll,'1']],sig)
    chain([pp(14.5,0),pp(16.2,2.5),pads[cn,'1']],sig)
    ground(pads[ll,'2'],pp(21.6,-2.5))
    ground(pads[cn,'2'],pp(21.6,2.5))
    ground(pads[tg,'1'],pp(29.0,0))
    # Radial node ID and three component identifiers placed off pads.
    silk(f'{n:02d}',pp(30.5,0),readable(ang-90),1.15)
    silk(cc,pp(10,1.6),readable(ang),.8)
    silk(ll,pp(15.4,-2.5),readable(ang),.8)
    silk(cn,pp(15.4,2.5),readable(ang),.8)
    silk('S',pp(24,-2.05),readable(ang),.8)
    silk('G',pp(27.6,-2.05),readable(ang),.8)
place('C27',edge(0,0),0)
place('TP27',edge(0,-2.5),0)
place('TP28',edge(0,2.5),0)
# Single central bus capacitor. Only a common-node parasitic, not a fitted pairwise network.
tr(pads['C27','1'],ring[6],'/BUS',.45)
tr(pads['TP27','1'],ring[10],'/BUS',.45)
ground(pads['C27','2'],edge(2.15,0))
ground(pads['TP28','1'],edge(1.55,2.5))
silk('B',edge(1.8,-2.5),0,.8)
silk('G',edge(-1.8,2.5),0,.8)
silk('C27',edge(-3.1,0),90,.8)
# Nonconductive backside label.
t=p.PCB_TEXT(B); t.SetText('CRIMSON UNIVERSITY | SGI-004 REV A | 13 LC SITES'); t.SetPosition(edge(0,0)); t.SetTextSize(xy(1.1,1.1)); t.SetTextThickness(p.FromMM(.16)); t.SetLayer(p.B_SilkS); t.SetMirrored(True); B.Add(t)
s=p.PCB_SHAPE(B); s.SetShape(p.SHAPE_T_CIRCLE); s.SetCenter(edge(0,0)); s.SetEnd(edge(32,0)); s.SetWidth(p.FromMM(.05)); s.SetLayer(p.Edge_Cuts); B.Add(s)
# Continuous bottom return plane, inset 0.5 mm from routed edge.
z=p.ZONE(B); z.SetLayer(p.B_Cu); z.SetNet(nets['/GND']); z.SetLocalClearance(p.FromMM(.25)); z.SetPadConnection(p.ZONE_CONNECTION_FULL); z.SetMinThickness(p.FromMM(.25))
poly=z.Outline(); poly.NewOutline()
for i in range(260):
    a=2*math.pi*i/260; q=edge(31.5*math.cos(a),31.5*math.sin(a));poly.Append(q.x,q.y)
B.Add(z)
p.SaveBoard(str(D/'SGI004_RevA.kicad_pcb'),B)
print('Generated',len(list(B.GetFootprints())),'footprints;',len(list(B.GetTracks())),'track/via objects')
