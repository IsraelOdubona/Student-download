#!/usr/bin/env python3

# display a welcome message
print("The Invoice program")
print()
print("Enter n to end program")
print()

number_of_invoices = "y"

while number_of_invoices.lower() == "y":

    # get user entries
    customer_type = input("Enter customer type (r/w):\t")
    invoice_total = float(input("Enter invoice total:\t\t"))
    print()

    # determine discounts for Retail customers
    if customer_type.lower() == "r":
        if 0 < invoice_total < 100:
            discount_percent = 0
        elif invoice_total < 250:
            discount_percent = 0.10
        elif invoice_total < 500:
            discount_percent = 0.20
        else:
            discount_percent = 0.25

    # determine discounts for Wholesale customers   
    elif customer_type.lower() == "w":
        if invoice_total < 500:
            discount_percent = 0.40
        else:
            discount_percent = 0.50

    # set discount to zero if neither Retail nor Wholesale
    else:
        discount_percent = 0

    # calculate discount amount and new invoice total
    discount_amount = round(invoice_total * discount_percent, 2)
    new_invoice_total = invoice_total - discount_amount

    # display the results
    print(f"Invoice total:\t\t{invoice_total}")
    print(f"Discount percent:\t{discount_percent}")
    print(f"Discount amount:\t{discount_amount}")
    print(f"New invoice total:\t{new_invoice_total}")
    print()

   
    number_of_invoices = input("Do you have another invoice to process? (y/n): ")
    print()

print("Bye!")
