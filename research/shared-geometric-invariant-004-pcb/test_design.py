"""Independent expected-connectivity and circuit-model regressions."""
import csv,json,unittest,xml.etree.ElementTree as ET,pathlib
import numpy as np
import predict as m
D=pathlib.Path(__file__).resolve().parent
class Design(unittest.TestCase):
    def test_expected_netlist(self):
        tree=ET.parse(D/'checks/netlist.xml'); actual={}
        for n in tree.findall('./nets/net'):
            actual[n.get('name')]={(x.get('ref'),x.get('pin')) for x in n.findall('node')}
        expected={'/BUS':{('C27','1'),('TP27','1')},'/GND':{('C27','2'),('TP28','1')}}
        for n in range(1,14):
            expected[f'/N{n:02}']={(f'C{n}','1'),(f'C{n+13}','2'),(f'L{n}','1'),(f'TP{n}','1')}
            expected['/BUS'].add((f'C{n+13}','1'))
            expected['/GND'].update({(f'C{n}','2'),(f'L{n}','2'),(f'TP{n+13}','1')})
        self.assertEqual(actual,expected)
        self.assertEqual(len(tree.findall('./components/comp')),68)
    def test_position_file(self):
        with (D/'fab/placement.csv').open() as f: refs={r['Ref'] for r in csv.DictReader(f)}
        self.assertEqual(refs,{f'C{i}' for i in range(1,28)}|{f'L{i}' for i in range(1,14)})
    def test_drc_and_erc_receipts(self):
        j=json.loads((D/'checks/drc.json').read_text())
        for k in ('violations','unconnected_items','schematic_parity'): self.assertEqual(j[k],[])
        self.assertIn('ERC messages: 0  Errors 0  Warnings 0',(D/'checks/erc.rpt').read_text())
    def test_nominal_modes(self):
        l,c0,cc,cb,_=m.load_values(None); f=m.modes(l,c0,cc,cb)
        np.testing.assert_allclose(f[:-1],1/(2*np.pi*np.sqrt(1e-6*2e-9)),rtol=1e-13)
        self.assertAlmostEqual(f[-1]/1e6,4.862263826,8)
        self.assertGreater(f[-1],m.modes(l,c0,cc,10*cb)[-1])
    def test_rotation_symmetry_of_loaded_response(self):
        l,c0,cc,cb,r=m.load_values(None)
        a=m.response(4.2e6,l,c0,cc,cb,r,drive=0,observe=1)
        b=m.response(4.2e6,l,c0,cc,cb,r,drive=7,observe=12)
        np.testing.assert_allclose([a[0],a[1],a[13]],[b[7],b[12],b[13]],rtol=1e-12)
    def test_disconnected_coupler_control(self):
        l,c0,cc,cb,r=m.load_values(None);cc[1]=0
        a=m.response(4.2e6,l,c0,cc,cb,r)
        self.assertEqual(a[1],0j)
if __name__=='__main__':unittest.main()
