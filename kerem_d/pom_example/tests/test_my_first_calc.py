import unittest


class testMyFirstCalc(unittest.TestCase):


#rules
# 1. the name of the file must start with the word test
# 2. each test must start with test


    def test_diff(self):

        summery = 5-2

        assert summery==3,"our code did not suport diff "


    def test_summery(self):

        summery = self.num1 + self.num2


        assert summery==9,"our code did not suport summery "
        result=summery*2
        print (result)

    def test_multiple(self):
        num3=5
        num4=9
        multiple = self.num1 * self.num2
        multiple2 = num3 * num4
        assert multiple==7,"our code did not suport multiple "


