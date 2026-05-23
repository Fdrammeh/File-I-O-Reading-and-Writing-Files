import csv

total_revenue = 0
revenue_per_product ={}
total_qty_sold_product ={}
daily_revenue = {}

#sales_data = []

with open("sales_data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        #sales_data.append(row)
        print(row)
        date =row["date"]
        product = row["product" ]
        quantity = int(row["quantity"])
        price = float(row["price"])
        #print(date, product, quantity, price)
        revenue = quantity * price
        #print(revenue)
        total_revenue += revenue

        if product not in revenue_per_product:
            revenue_per_product[product]= 0
        revenue_per_product[product]+= revenue

        if product not in total_qty_sold_product:
            total_qty_sold_product[product]= 0
        total_qty_sold_product[product]+= quantity

        if date not in daily_revenue:
            daily_revenue[date]= 0
        daily_revenue[date]+= revenue


print(revenue_per_product)
print(total_qty_sold_product)
print(daily_revenue)
highest_day = max(daily_revenue, key= daily_revenue.get)
highest_day_revenue = daily_revenue[highest_day]
print(highest_day)
print(highest_day_revenue)


        

print(total_revenue)

#print(sales_data)
    


#total_revenue = 0.0
#revenue_per_product = defaultdict


report_lines = []

total_sales = 1749
items_sold = 68

with open("sales_report.txt", mode="w") as file:
    file.write("SALES REPORT\n")
    file.write("=" * 40 +"\n\n")
    file.write(f"Total Revenue: ${total_revenue:.2f}\n")
    file.write("Revenue Per Product:\n")
    for product, revenue in revenue_per_product.items():
        file.write(f"  {product}: ${revenue:.2f}\n")

    file.write("\nTotal Quantity Sold Per Product:\n")
    for product, quantity in total_qty_sold_product.items():
        file.write(f"  {product}: {quantity}\n")

        file.write("\nDay With Highest Revenue:\n")
        file.write(
            f" {highest_day_revenue:.2f}\n "
        )
            #f"${daily_revenue[highest_day_revenue]:.2f}\n"
        

    
    #file.write(f"Items Sold: {items_sold}\n")
    #print("Sales report generated: sales_report.txt")

    #`file.write("Sales Data")
    #file.write("=" * 40 + "\\n\\n")

    #print("Report written to Sales_report.txt")
               


#with open("sales_report.txt", "w") as file:
with open("product_summary.csv", "w") as summary_file:
    fieldnames = ["product", "total_quantity", "total_revenue"]

    writer = csv.DictWriter(summary_file, fieldnames=fieldnames)
    writer.writeheader()

    #quantity_per_product =[]
    #total_quantity = []

    for product in total_qty_sold_product:
        writer.writerow({
        "product": product,
        "total_quantity": total_qty_sold_product[product],
        "total_revenue": f"{revenue_per_product[product]:.2f}"  
    })

    #print(product)
    #print(total_quantity)
    #print(total_revenue)

print("Report written to product_summary.csv")


