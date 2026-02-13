
class Product:
    def __init__(self, name="", price=0.0, discountPercent=0, quantity=0):
        self.name = name
        self.price = price
        self.discountPercent = discountPercent
        self.quantity = quantity

    def getQuantity(self):
        return self.quantity

    def getSubTotal(self):
        return (self.price - (self.price * self.discountPercent / 100)) * self.quantity

    def getDiscountAmount(self):
        return self.price * self.discountPercent / 100

    def getDiscountPrice(self):
        return self.price - self.getDiscountAmount()

    def getPriceStr(self, country):
        priceStr = f"{self.price:.2f}"
        if country == "US":
            priceStr += " USD"
        elif country == "DE":
            priceStr += " EUR"
        elif country == "CA":
            priceStr += " CAD"
        return priceStr