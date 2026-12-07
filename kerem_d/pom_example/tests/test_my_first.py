import unittest


class myFirstPytest(unittest.TestCase):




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


