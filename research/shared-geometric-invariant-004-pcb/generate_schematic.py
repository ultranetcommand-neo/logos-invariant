#!/usr/bin/env python3
"""Generate the single-sheet SGI-004 Rev A schematic (KiCad 10)."""
import pathlib, uuid
P = pathlib.Path(__file__).resolve().parent
NS = uuid.UUID('d3ff99f7-e819-4db0-b0e6-23056979a1a1')
def uid(s): return str(uuid.uuid5(NS,s))
root = uid('root')
def fmt(n): return f'{n:.4f}'.rstrip('0').rstrip('.') or '0'
def at(x,y): return f'{fmt(x)} {fmt(y)}'
def quote(s): return '"'+s.replace('"','\\"')+'"'
def lib_symbol(lib,name):
    # KiCad's installed symbols are the authoritative library.
    raw = pathlib.Path(f'/usr/share/kicad/symbols/{lib}.kicad_sym').read_text()
    mark = f'\n\t(symbol "{name}"\n'
    start = raw.index(mark)+2
    end=raw.index('\n\t)', start)+3
    return raw[start:end].replace(f'(symbol "{name}"',f'(symbol "{lib}:{name}"',1)
out=[f'(kicad_sch (version 20250114) (generator "eeschema") (generator_version "9.0") (uuid "{root}") (paper "A3")',
    '(title_block (title "SGI-004 | 13-node passive capacitor-bus experiment") (date "2026-12-25") (rev "A") (company "Crimson University") (comment 1 "Experimental prototype | No physical qualification"))',
    '(lib_symbols '+''.join(lib_symbol(*s) for s in [('Device','C'),('Device','L'),('Connector','TestPoint')])+')']
def wire(x1,y1,x2,y2):
    out.append(f'(wire (pts (xy {at(x1,y1)}) (xy {at(x2,y2)})) (stroke (width 0) (type default)) (uuid "{uid("wire"+at(x1,y1)+at(x2,y2))}"))')
def junction(x,y):
    out.append(f'(junction (at {at(x,y)}) (diameter 0) (color 0 0 0 0) (uuid "{uid("junction"+at(x,y))}"))')
def label(t,x,y):
    out.append(f'(label "{t}" (at {at(x,y)} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid("label"+t+at(x,y))}"))')
def notes(t,x,y,size=1.8):
    out.append(f'(text {quote(t)} (at {at(x,y)} 0) (effects (font (size {size} {size}) (bold yes)) (justify left)) (uuid "{uid("text"+t)}"))')
C='Capacitor_SMD:C_0603_1608Metric'
L='SGI004:L_Coilcraft_1008CS'
TP='TestPoint:TestPoint_Pad_D2.0mm'
def symbol(lib,ref,val,foot,x,y,pins):
    sym=f'(symbol (lib_id "{lib}") (at {at(x,y)} 0) (unit 1) (in_bom {"no" if ref.startswith("TP") else "yes"}) (on_board yes) (dnp no) (uuid "{uid(ref)}")'
    for key,v,px,py,hide in [('Reference',ref,x+3.81,y-1.27,False),('Value',val,x+3.81,y+1.27,False),('Footprint',foot,x,y,True),('Datasheet','',x,y,True),('Description','',x,y,True)]:
        sym+=f'(property "{key}" {quote(v)} (at {at(px,py)} 0) (effects (font (size 1.27 1.27)) (justify left) {"(hide yes)" if hide else ""}))'
    for i in range(1,pins+1): sym+=f'(pin "{i}" (uuid "{uid(ref+"-pin"+str(i))}"))'
    sym+=f'(instances (project "SGI004_RevA" (path "/{root}" (reference "{ref}") (unit 1)))))'
    out.append(sym)
for n in range(1,14):
    i=n-1; x=17.78+(i%4)*96.52; y=20.32+(i//4)*62.23
    a,b,c,d=x+12.7,x+30.48,x+48.26,x+67.31
    notes(f'NODE {n:02d}',x,y)
    symbol('Device:C',f'C{n+13}','1nF',C,a,y+10.16,2)
    symbol('Device:L',f'L{n}','1uH',L,a,y+27.94,2)
    symbol('Device:C',f'C{n}','1nF',C,b,y+27.94,2)
    symbol('Connector:TestPoint',f'TP{n}',f'N{n:02d}',TP,c,y+17.78,1)
    symbol('Connector:TestPoint',f'TP{n+13}','GND',TP,d,y+38.10,1)
    wire(a,y+6.35,a,y+2.54); label('BUS',a,y+2.54)
    wire(a,y+13.97,a,y+17.78); wire(a,y+17.78,a,y+24.13)
    wire(a,y+17.78,b,y+17.78); wire(b,y+17.78,c,y+17.78)
    wire(b,y+17.78,b,y+24.13); junction(a,y+17.78); junction(b,y+17.78); label(f'N{n:02d}',b,y+17.78)
    wire(a,y+31.75,a,y+38.10); wire(b,y+31.75,b,y+38.10)
    wire(a,y+38.10,b,y+38.10); wire(b,y+38.10,d,y+38.10); junction(b,y+38.10); label('GND',a,y+38.10)
# Bus block
x,y=17.78+96.52,20.32+3*62.23
notes('COMMON BUS',x,y)
a,b,c=x+12.7,x+30.48,x+48.26
symbol('Device:C','C27','1nF',C,a,y+22.86,2)
symbol('Connector:TestPoint','TP27','BUS',TP,b,y+12.70,1)
symbol('Connector:TestPoint','TP28','GND',TP,c,y+35.56,1)
wire(a,y+12.70,a,y+19.05); wire(a,y+12.70,b,y+12.70); label('BUS',a,y+12.70)
wire(a,y+26.67,a,y+35.56); wire(a,y+35.56,c,y+35.56); label('GND',a,y+35.56)
notes('13 identical LC sites | C1-C13 shunt; C14-C26 coupling; C27 bus shunt',x+88.9,y+7.62,1.4)
notes('TP1-13 signal; TP14-26 ground; TP27 BUS; TP28 ground',x+88.9,y+15.24,1.4)
notes('Low-voltage bench only. All test pads open except selected probes.',x+88.9,y+22.86,1.4)
out.append('(sheet_instances (path "/" (page "1"))) (embedded_fonts no))')
if __name__=='__main__': (P/'SGI004_RevA.kicad_sch').write_text('\n'.join(out)+'\n')
