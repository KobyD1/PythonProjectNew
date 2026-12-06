from kerem_d.playwright_example.utils import Utils

utils = Utils()

page  = utils.start_test("https://www.saucedemo.com/")

utils.end_test()


