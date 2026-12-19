import unittest
from engine import parse,features,tail,F,plan,evaluate
class Checks(unittest.TestCase):
    def test_known(self):
        words='בראשית ברא אלהים את השמים ואת הארץ'.split()
        body=''.join(f'<w lemma="b/{1254 if j==1 else 0} a">{w}</w>' for j,w in enumerate(words))
        xml='<root xmlns="urn:test"><verse osisID="Gen.1.1">'+body+'<note><w>א</w></note></verse></root>'
        _,size,m,_,s=next(parse(xml))
        self.assertEqual(s,[913,203,86,401,395,407,296])
        self.assertEqual(size,28)
        self.assertEqual(m,(True,False,False))
    def test_constraints(self):
        self.assertEqual(features([3627]),(True,False,False))
        self.assertEqual(features([15,28])[1:],(True,True))
        self.assertFalse(features([15])[1])
        self.assertFalse(features([21,1])[1])
        self.assertEqual(plan()['geometry']['repairs'],[[82,2],[82,81]])
    def test_no_hit(self):
        self.assertEqual(tail([(3,1,0)],0),1)
        self.assertFalse(evaluate({'A.1.1':(20,[False]*3,[True]*3)})['creation']['passed'])
    def test_exact(self):
        self.assertEqual(tail([(4,2,2)],1),F(5,6))
        self.assertEqual(tail([(4,2,2),(2,1,1)],2),F(1,2))
        self.assertEqual(tail([(4,2,2),(2,1,1)],3),F(1,12))
    def test_positive(self):
        rows={f'A.1.{i}':(26,[i<3]*3,[i<3]*3) for i in range(20)}
        a=evaluate(rows)['creation']
        self.assertEqual(a['observed'],3)
        self.assertTrue(a['passed'])
if __name__=='__main__':
    unittest.main()
