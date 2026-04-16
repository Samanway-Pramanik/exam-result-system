from src.ingest import load_data
from src.process import process_data
from src.store import store_data
from src.query import get_result

df = load_data()

df = process_data(df)

store_data(df)

print("Data processed and stored successfully\n")

#asking user for roll number
roll = int(input("Enter Roll Number: "))

#fetching result
result = get_result(roll)

# print result
print("\nStudent Result:\n")
print(result)