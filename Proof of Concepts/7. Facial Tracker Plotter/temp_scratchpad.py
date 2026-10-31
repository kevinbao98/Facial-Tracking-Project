import pandas as pd

# Your python list (can be a flat list or a list of rows)
my_list = ["Apple", "Banana", "Cherry", "Date"]

# Convert the list to a DataFrame
df = pd.DataFrame(my_list, columns=["Fruit Name"])

# Save to an Excel file (index=False hides row numbers)
df.to_excel("fruits.xlsx", index=False)