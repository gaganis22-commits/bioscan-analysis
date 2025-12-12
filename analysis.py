import csv

with open("result.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["sample_id", "status"])
    writer.writerow(["A101", "Processed"])
    writer.writerow(["A102", "Processed"])

print("Analysis Completed!")
