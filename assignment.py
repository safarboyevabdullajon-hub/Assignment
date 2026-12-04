def read_amount(text):
    cleaned = text.strip()
    if not cleaned.isdigit():
        raise ValueError("amount must be a whole number")
    integer = int(cleaned)
    if integer < 1 or integer > 5:
        raise ValueError("amount must be from 1 to 5")
    return integer


def sell(stock, item, amount):
    available = stock[item]
    if amount > available:
        raise ValueError(f"only {available} left")
    stock[item] -= amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'item: amount'")
    raw_item, raw_amount = line.split(":")
    item = raw_item.strip().lower()
    amount = read_amount(raw_amount)
    sell(stock, item, amount)
    sale_record = (item, amount)
    return sale_record


stock = {"charger": 4, "cable": 3, "case": 5, "headphones": 2}
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, sale)
        item, amount = sale_record
        sold[item] = sold.get(item, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown item {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for item, count in sold.items():
        print(f"  {item}: {count}")

    best_item = ""
    best_count = 0
    for item, count in sold.items():
        if count > best_count:
            best_item = item
            best_count = count
    print(f"Best seller: {best_item} ({best_count} pieces)")

out_of_stock = [item for item, count in stock.items() if count == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")