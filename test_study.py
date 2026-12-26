import unittest
from study import *

class TestStudy(unittest.TestCase):
    def test_partition(self):
        self.assertEqual(sum(COUNTS),comb(52,5))
        self.assertEqual(COUNTS[-1],40)
    def test_categories(self):
        cases=[[0,5,10,15,20],[0,1,6,11,16],[0,1,4,5,9],[0,1,2,4,9],
               [48,1,6,11,12],[0,4,8,12,20],[0,1,2,4,5],[0,1,2,3,4],[32,36,40,44,48]]
        for i,row in enumerate(cases):
            self.assertEqual(histogram(np.array([row[::-1]]))[i],1)
    def test_wheel(self):
        self.assertEqual(histogram(np.array([[48,0,4,8,12]]))[8],1)
        self.assertEqual(histogram(np.array([[48,0,4,8,16]]))[5],1)
    def test_repeatable(self):
        a=sample(np.random.default_rng(6),1234)
        self.assertEqual(a.sum(),1234)
        np.testing.assert_array_equal(a,sample(np.random.default_rng(6),1234))
    def test_entropy(self):
        self.assertEqual(entropy(np.array([0,.5,.5])),1)
    def test_full_census(self):
        np.testing.assert_array_equal(census(),COUNTS)

