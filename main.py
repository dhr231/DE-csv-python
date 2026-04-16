import csv
from datetime import datetime

total = 0
truck_data={}

with open("d4_truckdata.csv","r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        expense = int(row["expense"])
        truck=row["truck"]

        total+=expense

        if truck in truck_data:
            truck_data[truck]+=expense
        else:
            truck_data[truck] = expense
        
print("Total expense :", total)

print("\nTruck-wise Expense: ")
for truck, amt in truck_data.items():
    print(truck, ":", amt)

with open("report.txt", "a") as f:
    f.write(f"\nDate: {datetime.now()}\n")
    f.write(f"Total expense: {total}\n")

    for truck, amt in truck_data.items():
        f.write(f"{truck}: {amt}\n")
max_truck = max(truck_data, key=truck_data.get)
sorted_data = sorted(truck_data.items(), key=lambda x:x[1], reverse=True)
print("Highest expense truck: ", max_truck)