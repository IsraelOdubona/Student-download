from objects import Product, Book, Movie, Album

def show_products(products):
    print("PRODUCTS")
    for i, product in enumerate(products, start=1):
        print(f"{i}. {product.getDescription()}")
    print()

def show_product(product):
    w=18
    print("PRODUCT DATA")
    print(f"{'Name:':{w}}{product.name}")
    if isinstance(product, Book):
        print(f"{'Author:':{w}}{product.author}")
    if isinstance(product, Movie):
        print(f"{'Year:':{w}}{product.year}")
    print(f"{'Discount price:':{w}}{product.getDiscountPrice():.2f}")
    if isinstance(product, Album):
        print(f"{'Artist:':{w}}{product.artist}")
    print()

def get_products():
    # return a tuple of Product, Book, and Movie objects
    return (Product("Stanley 13 Ounce Wood Hammer", 12.99, 62),
            Book("The Big Short", 15.95, 34, "Michael Lewis"),
            Book("Things Fall Apart", 9.99, 25, "Chinua Achebe"),
            Movie("The Holy Grail - DVD", 14.99, 68, 1975),
            Album("The Dark Side of the Moon", 10.99, 20, "Pink Floyd"),
            Album("Thriller", 9.99, 15, "Michael Jackson"))

def get_product(products):
    while True:
        try:
            number = int(input("Enter product number: "))
            if number < 1 or number > len(products):
                print("Product number out of range. Please try again.")
            else:
                return products[number-1]
        except ValueError:
            print("Invalid number. Please try again.")
        print()
            
def main():
    print("The Product Viewer program")
    print()
    
    products = get_products()
    show_products(products)

    choice = "y"
    while choice.lower() == "y":
        product = get_product(products)
        show_product(product)

        choice = input("View another product? (y/n): ")
        print()

    print("Bye!")

if __name__ == "__main__":
    main()
