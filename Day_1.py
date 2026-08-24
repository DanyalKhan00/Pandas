# All About Pandas Series .............

# import pandas as pd
# data = ["dani","aimi","emo","mno","zro"]
# x = pd.Series(data, index = [1,2,3,4,5])
# print(x)

# import pandas as pd
# data = ("Dani","Aimi","Samar","Sun")
# index= [100,200,300,400]
# var = pd.Series(data,index)
# print(var)
# print(type(var))


# import pandas as pd
# marks = pd.Series([65,82,74,55,91])
# print(marks)
# print("Marks > 70", marks[marks>70])
# print("Average : ", marks.mean())


# import pandas as pd
# marks = pd.Series([60,65,34,56,90,76,43],index =["aimi","Dani","samar","sun","mad","zar","san"])
# print(marks)
# print("Sun Marks :",marks["sun"])
# print("marks > 60",marks[marks>60])

# import pandas as pd
# temperature = pd.Series([56,67,87,12,45,100,-54,-3,11])
# print("Highest : ",temperature.max())
# print("Lowest : ",temperature.min())
# print("Moderate : ",temperature.mean())


# import pandas as pd
# grades = pd.Series([56,54,23,45,90,12,9,89])
# print(grades.where(grades >=50,"fail"))

# import pandas as pd
# grades = pd.Series(["A+","A","B","A+","B","C"])
# print(grades.value_counts())

# import pandas as pd
# pan = []
# n = int(input("Enter How Many Number U Want : "))
# for i in range(n):
#     name=input("Enter Your Name : ")
#     pan.append(name)
# x = pd.Series(pan)
# print(x)



# import pandas as pd
# pan = []
# n = int(input("Enter How Many Number U Want : "))
# for i in range(n):
#     marks=int(input("Enter Student marks : "))
#     pan.append(marks)
# x = pd.Series(pan)
# print("series : " , x)
# print("Average Of Series : ", x.mean())


# import pandas as pd

# n = int(input("Enter The Size : " ))
# product = []
# prices = []
# for i in range(n):
#     name = input("Enter the Product Name : ")
#     product.append(name)
#     price = int(input("Enter the Price of Product : "))
#     prices.append(price)
# series = pd.Series(product, index= prices)
# print(series)
# print()

# print("Maximum Price Index : ", series.idxmax())
# print("Maximum Price : ", series.max())


# All About Pandas Data Frame .......
# import pandas as pd
 
# lst = ['Geeks', 'For', 'Geeks', 'is', 
#             'portal', 'for', 'Geeks']

# df = pd.DataFrame(lst)
# print(df)


import pandas as pd
 
# data = {'Name':['Tom', 'nick', 'krish', 'jack'],
#         'Age':[20, 21, 19, 18]}
 
# df = pd.DataFrame(data)
 
# print(df)
# data = {'name':["Dani","aimi","sund","sana"],'age':[19,18,20,22]}
# x = pd.DataFrame(data)
# print(x)
# print(x.head(2))
# print(x.tail(3))
# print(x.shape)
# print(x.columns)
# print(x.size)
# print(x.values)


# import pandas as pd
# data = {"Name":["Dany","Aimi","Sana","zarar"],
#         "Age" : [19,18,20,22,],
#         "Marks" :[90,87,80,78]}
# df = pd.DataFrame(data)
# print(df,df.shape)
# print(df.index)
# print()
# print(df.dtypes)
# print()
# print(df.info())
# print(df.describe())

# import pandas as pd
# data = {
#     "Product": ["Laptop", "Phone", "Tablet", "Headphones"],
#     "Price": [80000, 50000, 30000, 5000],
#     "Quantity": [2, 5, 3, 10]
# }
# df = pd.DataFrame(data)
# print(df.shape)
# print(df.columns)
# print(df.index)
# print(df.dtypes)
# print(df.info())
# print(df.describe())