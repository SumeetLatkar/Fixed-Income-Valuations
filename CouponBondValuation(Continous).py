from math import exp as e

class CouponBondValuation:

    def __init__(self, principal, coupon, maturity, interest_rate):

        self.principal = principal
        self.coupon = coupon / 100
        self.maturity = maturity
        self.interest_rate = interest_rate / 100

    def calculate_present_value(self, x, n):

        return x * e(-n*self.interest_rate)

    def calculate_price(self):

        price = 0
        for t in range(1 , self.maturity+1):

            #summation of present value of all coupons
            price = price + self.calculate_present_value(self.principal * self.coupon, t)

            #present value of principal

        price = price + self.calculate_present_value(self.principal, self.maturity)

        return price

if __name__ == '__main__':

    bond = CouponBondValuation(4000, 10, 6, 12)
    print("Bond Price: %.2f" %bond.calculate_price())

