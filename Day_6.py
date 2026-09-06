# All About How To Handle Missing Data ..

# import pandas as pd
# import numpy as np
# data = {
#     "Name": ["Ali", "Ahmed", "Usman", "Hamza"],
#     "Marks": [80, np.nan, 90, np.nan]
# }
# df = pd.DataFrame(data)

# average = df["Marks"].mean()
# df["Marks"] = df["Marks"].fillna(average)
# print(df)



# import pandas as pd
# import numpy as np

# data = {
#     "Name": ["Ali", "Ahmed", "Usman", "Hamza"],
#     "Marks": [80, np.nan, 90, 75],
#     "City": ["Lahore", "Karachi", np.nan, "Islamabad"]
# }
# x = pd.DataFrame(data)
# new = x.dropna()
# print(new)



# import pandas as pd
# import numpy as np

# data = {
#     "Name": ["Ali", "Ahmed", "Usman"],
#     "Marks": [80, np.nan, 90],
#     "City": [np.nan, "Karachi", "Lahore"]
# }

# df = pd.DataFrame(data)
# print(df.isna())



# import pandas as pd
# import numpy as np

# data = {
#     "Name": ["Ali", "Ahmed", "Usman"],
#     "Marks": [80, "N/A", 90]
# }

# df = pd.DataFrame(data)
# df=df.replace("N/A","Dani")
# print(df)


import pandas as pd
# import numpy as np

# data = {
#     "Marks": [60, 70, np.nan, 90, 100]
# }

# df = pd.DataFrame(data)
# x =df["Marks"].interpolate()
# print(x)


# All About Sorting .........................

# import pandas as pd
# x = pd.read_csv("C:\\Users\\Officer Danyal\\Desktop\\Book1.csv")
# print(x)
# l= x.sort_values("RollNo",ascending=True)
# print(l)



# import pandas as pd
# data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
#         'Age': [25, 30, 35, 40],
#         'Score': [85, 90, 95, 80]}
# df = pd.DataFrame(data)

# sorted_df = df.sort_values('data')
# print(sorted_df)


# ALL About Groupby and Aggregating
# import pandas as pd
# x = pd.read_csv("C:\\Users\\Officer Danyal\\Desktop\\Book1.csv")
# print(x)
# l= x.groupby("Student Name")
# print(l)
# for i,j in l:
#     print(i,j)


# import pandas as pd
# data = pd.DataFrame({"name":["ali","aimi","aimi","samar","ali","dani","samar","aimi"],
#                      "Age":[12,34,12,34,15,33,15,33]})
# print(data)
# new = data.groupby(["name"])
# for i,j in new:
#     print(i,j)

# import pandas as pd

# data = {
#     "Name": ["Ali", "Ahmed", "Sara", "Ali", "Sara", "Ahmed"],
#     "Department": ["IT", "HR", "IT", "IT", "HR", "HR"],
#     "Salary": [50000, 40000, 60000, 55000, 45000, 48000],
#     "Age": [25, 30, 28, 26, 29, 32]
# }
# df = pd.DataFrame(data)
# print(df)
# x = df.groupby("Department")["Salary"].mean()
# print(x)
# print()



# import pandas as pd

# data = {
#     "Name": ["Ali", "Ahmed", "Sara", "Ali", "Sara", "Ahmed"],
#     "Department": ["IT", "HR", "IT", "IT", "HR", "HR"],
#     "Salary": [50000, 40000, 60000, 55000, 45000, 48000],
#     "Age": [25, 30, 28, 26, 29, 32]
# }
# df = pd.DataFrame(data)
# print(df)
# x = df.groupby("Department")[["Salary","Age"]].mean()
# print(x)
# print()