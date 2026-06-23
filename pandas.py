#Pandas:-
#it is an open-source Python library used for data manipulation, data analysis, and handling structured data efficiently

#Main Data Structures
# 1. Series – One-dimensional labeled array

import pandas as pd
s = pd.Series([10, 20, 30, 40])
print(s)


# 2. DataFrame – Two-dimensional table with rows and columns


import pandas as pd
df = pd.DataFrame({
    "Name": ["Manoj", "Kumar"],
    "Age": [22, 21]
})
print(df)
