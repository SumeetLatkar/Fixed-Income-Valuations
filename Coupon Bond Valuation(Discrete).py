
class CouponBond:

    def __init__(self, principal, coupon, maturity, interest_rate):
        self.principal = principal
        self.coupon = coupon / 100
        self.maturity = maturity
        self.interest_rate = interest_rate / 100

    def present_value(self, x, n):
        return x / (1+self.interest_rate)**n

    def calculate_price(self):

        price = 0

        # discount the coupon payments
        for t in range(1, self.maturity+1):
            price = price + self.present_value(self.principal * self.coupon, t)

        # discount principal amount

        price = price + self.present_value(self.principal, self.maturity)

        return price


if __name__ == '__main__':

    bond = CouponBond(1000, 10, 5, 4)
    print("Bond Price: %.2f" %bond.calculate_price())