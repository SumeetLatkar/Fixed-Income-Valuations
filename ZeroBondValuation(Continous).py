from math import exp as e

class ZeroBondValuation:

    def __init__(self, principal, interest_rate, maturity):

        self.principal = principal
        self.interest_rate = interest_rate / 100
        self.maturity = maturity

    def calulate_present_value(self, x, n):
        return x * e(-n*self.interest_rate)

    def calulate_price(self):
        return self.calulate_present_value(self.principal, self.maturity)


if __name__ == '__main__':
    bond = ZeroBondValuation(1000, 8, 2)
    print("Bond value : %.2f" %bond.calulate_price())
