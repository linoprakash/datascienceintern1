import pandas as pd
import numpy as np

# Updated data: Customer 101 now appears exactly 2 times total
data = {
    'Customer_ID': [101, 102, 103, 104, 101, 105, 106, 107],
    'Age': [25, np.nan, 47, 31, 25, 112, 19, np.nan],  
    'Product': ['Laptop', 'Phone', 'Tablet', 'Laptop', 'Laptop', 'Phone', 'Tablet', 'Phone'],
    'Price': ['$1200', '$800', '$400', '$1200', '$1200', '$800', '$400', '$800'] 
}

# Let's fix the list length so everything matches perfectly
data['Customer_ID'] = [101, 102, 103, 104, 101, 105, 106, 107] 
# Row index 0 is the first 101. Row index 4 is the second 101.

df = pd.DataFrame(data)

# Save the updated dataset
df.to_csv('data.csv', index=False)

print("Success! 'data.csv' updated. Customer 101 appears exactly 2 times.")