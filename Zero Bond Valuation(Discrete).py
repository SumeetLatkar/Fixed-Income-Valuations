
class ZeroCouponBond:

    def __init__(self, principal, maturity, interest_rate):
        #Principal amount
        self.principal = principal
        #Maturity
        self.maturity = maturity
        #Market_Interest_Rate
        self.interest_rate = interest_rate/100

    def calculate_present_value(self, x, n):
        return x / (1+self.interest_rate)**n

    def calculate_price(self):
        return self.calculate_present_value(self.principal, self.maturity)


if __name__== '__main__':

    bond = ZeroCouponBond(1000, 2, 4)
    print("Price of the bond in dollars: %.2f" %bond.calculate_price())
    
