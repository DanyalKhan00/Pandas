# import pandas as pd 
# dis = pd.read_csv("C://Users//Officer Danyal//Desktop//people.csv")
# print(dis)
# x = pd.read_csv("C://Users//Officer Danyal//Desktop//people.csv")
# print(x[["Student Name","RollNo","Gender"]])


# import pandas as pd
# data = {
#     "Name": ["Ali", "Ahmed", "Usman", "Hamza"],
#     "RollNo": [1, 2, 3, 4],
#     "Class": ["12th", "12th", "12th", "12th"],
#     "Marks": [85, 72, 91, 68]
# }
# df = pd.DataFrame(data)
# print(df)
# df.to_excel("C:\\Users\\Officer Danyal\\Desktop\\Pandas\\Danial.xlsx",index=False)
# x= pd.read_excel("C:\\Users\\Officer Danyal\\Desktop\\Pandas\\Danial.xlsx")
# print(x)
# k= x.tail(2)



# import pandas as pd

# data = {
#     "Name": ["Ali", "Ahmed", "Usman"],
#     "Marks": [85, 72, 91]
# }

# df = pd.DataFrame(data, index=["Student1", "Student2", "Student3"])

# print(df)
# print(df.iloc[1,1])

import pandas as pd
# data = {"Name":["Ali","samar","jabar"],"Age":[12,34,45],"Gender":["male","male","male"]}
# x = pd.DataFrame(data)
# print(x)

# s1 = pd.Series([1,2,3,4])
# s2 = pd.Series([5,6,7,8])
# s3 = s1 + s2
# print(s3)

import numpy as np
# v1 = np.array([1,2,3,4])
# v2 = np.array([4,5,6,7])
# v3 = np.dstack((v1 ,v2))
# print(v3)


# x = np.array ([1,2,3,4,5,6,7,8,9])
# for  i in x:
#     print(i)