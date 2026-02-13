
from objects import Product

productsList = []

# Displays a numbered list of product names
def show_products(products):
    print("PRODUCTS")
    for i, product in enumerate(products, start=1):
        print(f"{i}. {product.name}")
    print()

# Displays detailed information about a single product
def show_product(product):
    w = 18 

    print("PRODUCT DATA")
    print(f"{'Name:':{w}}{product.name}")
    print(f"{'Price:':{w}}{product.price:.2f}")
    print(f"{'Discount percent:':{w}}{product.discountPercent}%")
    print(f"{'Discount amount:':{w}}{product.getDiscountAmount():.2f}")
    print(f"{'Discount price:':{w}}{product.getDiscountPrice():.2f}")
    print(f"{'Quantity:':{w}}{product.getQuantity()}")
    print(f"{'Sub Total:':{w}}{product.getSubTotal():.2f}")
    print(f"{'Price with country:':{w}}{product.getPriceStr('CA')}")
    print()

# Creates Product objects and returns them as a tuple
def get_products():
    productsList.append(Product("Stanley 13 Ounce Wood Hammer", 12.99, 62, 10))
    productsList.append(Product('National Hardware 3/4" Wire Nails', 5.06, 0, 5))
    productsList.append(Product('National Hardware 3/4" Wire Nails', 5.06, 0, 5))

    return (productsList[0], productsList[1], productsList[2])

# Calculates and returns the total invoice amount
def get_InvoiceTotal():
    invoiceTotal = 0
    for p in productsList:
        invoiceTotal += p.getSubTotal()
    return invoiceTotal

# Prompts the user to select a product by number
def get_product(products):
    while True:
        try:
            number = int(input("Enter product number: "))

            # Validate product number range
            if number < 1 or number > len(products):
                print("Product number out of range. Please try again.")
            else:
                return products[number - 1]

        except ValueError:
            print("Invalid number. Please try again.")

        print()

# Main function that controls program execution
def main():
    print("The Product Viewer program\n")

    # Load product data
    products = get_products()

    # Display product list
    show_products(products)

    # Display invoice total
    print("The invoice total is\n")
    print(get_InvoiceTotal())
    print()

    # Allow user to view multiple products
    choice = "y"
    while choice.lower() == "y":
        product = get_product(products)
        show_product(product)
        choice = input("View another product? (y/n): ")
        print()

    print("Bye!")

# Start the program
if __name__ == "__main__":
    main()