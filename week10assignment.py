#The Sales Commission Tracker
def build_sales_log(sales_list):
    total_sum = {}

    for sale in sales_list:
        cleaned_string = sale.split("|")
        id = cleaned_string[0]
        sum = float(cleaned_string[2])
        
        if id not in total_sum: 
            total_sum[id] = sum
        else:
            total_sum[id] += sum
    return total_sum


def find_top_performer(sales_dict):
    highest_sum = 0
    top_id = ""
    for id, sum in sales_dict.items():
        if sum > highest_sum:
            highest_sum = sum
            top_id = id
    print(f"Top Performer is {top_id} with ${highest_sum:.2f}")



sales_list = [
    "E101|Laptop|1200.00",
    "E102|Mouse|25.50",
    "E101|Monitor|300.00",
    "E103|Headphones|150.00",
    "E102|Keyboard|50.00",
    "E103|Laptop|1000.00",
    "E101|Mousepad|15.00"
]

print("Sales Report:")
sales_dict = build_sales_log(sales_list)
for id, sum in sales_dict.items():
    print(f"{id}: ${sum:.2f}")


print("-"* 20)
find_top_performer(sales_dict)
