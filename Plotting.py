import csv
from Circuit_Calculator import Solve_DC
import matplotlib.pyplot as plt

data = []
with open('Measurements.csv', mode='r', newline='', encoding='utf-8') as file:
    circuit_data = csv.DictReader(file)
    for row in circuit_data:
        measurments = []
        Voltage = float(row['voltage'])
        Current = float(row['current'])
        rp_calc = Solve_DC(Voltage, Current)
        measurments.append(round(rp_calc[2], 4))
        measurments.append(round(rp_calc[3], 4))
        data.append(measurments)
        
# Data summary for file
print("Summary of the Data:")
max_resistor = data[0][0]
min_resistor = data[0][0]
total_resistance = 0
for row in data:
    if row[0] > max_resistor:
        max_resistor = row[0]
    if row[0] < min_resistor:
        min_resistor = row[0]
    total_resistance += row[0]

print(f"Max Resistance is: {max_resistor}")
print(f"Min Resistance is: {min_resistor}")
print(f"Average Resistance is {total_resistance/len(data)}")


# writing to the file
with open("output.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Resistance", "Power"])
    writer.writerows(data)

# plotting for the graph
x_values = []
y_values = []
with open("Measurements.csv", mode='r', newline="", encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        Voltage = float(row['voltage'])
        Current = float(row['current'])
        x_values.append(Current)
        y_values.append(Voltage)
plt.plot(x_values, y_values, "o")
plt.title("Voltage vs Current Graph For Circuit")
plt.xlabel("Current")
plt.ylabel("Voltage")

plt.savefig('images/voltage_vs_current.png', dpi=300, bbox_inches='tight')
plt.show()
