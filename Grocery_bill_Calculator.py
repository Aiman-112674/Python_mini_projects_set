
items = []
total = 0


print("Welcome to Grocery Billing System ")
print("Enter 'done' as item name to finish .\n")


while True:
    name = input("Item name: ")
    if name.lower() =="done":
        break
    try:
        price = float(input("Price (PKR): "))
        quantity = int (input("Quantity: "))
    except ValueError:
        print("Invalid input. Try again.")
        continue
item_total = price*quantity
total+= item_total

items.append((name,price,quantity,item_total))

discount = 0
if total > 1000:
    discount = total*0.10 #10% discount

sub_total = total-discount

#apply Gst(5%)

gst =sub_total*0.05
final_total = sub_total+gst

#print receipt
print("\n-----Receipt-----")
receipt_lines = []
receipt_lines.append ("------Grocery Store Receipt-----\n")


for item in items:
    line= print(f"{item[0]}: {item[2]} x {item[1]:.2f} = {item[3]:.2f}")
    print(line)
    receipt_lines.append(str(line))

print(f"\nTotal: {total:.2f}")
print(f"Discoount 10%: {discount:.2f}")
print(f"SubTotal: {sub_total:.2f}")
print(f"GST (5%): {gst:.2f}")
print(f"Final Total: {final_total:.2f}")

#add to receipt 

receipt_lines.append(f"\nTotal: {total:.2f}")
receipt_lines.append(f"Discoount 10%: {discount:.2f}")
receipt_lines.append(f"SubTotal: {sub_total:.2f}")
receipt_lines.append(f"GST (5%): {gst:.2f}")
receipt_lines.append(f"Final Total: {final_total:.2f}")

#save to file 

with open ("receipt.txt","w") as f:
    for line in receipt_lines:
        f.write(str(line) + "\n")
print("\n Receipt saved to 'receipt.txt' ")










