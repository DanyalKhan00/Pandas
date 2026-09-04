# All About Filtering in Pandas Data Frame
import pandas as pd
data = {
    "Name": ["Ali", "Ahmed", "Usman", "Hamza", "Bilal", "Zain"],
    "Marks": [85, 72, 91, 68, 55, 78],
    "Age": [18, 17, 18, 19, 17, 18],
    "Class": ["12th", "11th", "12th", "11th", "12th", "11th"]
}
df = pd.DataFrame(data)
#(1) : display only those students who have scored more than 80 marks.
# res = df[df["Marks"] > 80]
# print(res)

#(2) : display only those students who belong to the 12th class.
# res = df[df["Class"] == "12th"]
# print(res)

#(3) : display the names and marks of students who scored less than 70 marks.
# res = df[df["Marks"] < 70]
# print(res[["Name","Marks"]])

#(4) : display students who scored more than 75 marks AND belong to the 12th class.
# res = df[(df["Marks"]> 75) & (df["Class"] == "12th")]
# print(res[["Name","Class","Marks"]])

#(5) : display students who either belong to the 12th class OR have scored more than 90 marks.
# res = df[(df["Marks"]> 90) | (df["Class"]=="12th")]
# print(res)

#(6) : display students who are 18 years old, have scored more than 75 marks, and belong to the 12th class.
# res = df[(df["Age"]== 18) &(df["Marks"]> 75) & (df["Class"]=="12th")]
# print(res)

#(7) : display students whose marks are between 70 and 85, including both 70 and 85.
# res = df[(df["Marks"] > 70) & (df["Marks"]< 80 )]
# print(res)

#(8) : display all students who do not belong to the 11th class.
# res = df[(df["Class"] != "11th")]
# print(res)

#(9)  : display the students who satisfy all of the following conditions:
# Marks are 80 or above
# Age is 18
# Class is 12th

# res = df[(df["Marks"]>= 80) & (df["Age"]==18) & (df["Class"]=="12th")]
# print(res)


# All About Operation on DataFrame ....
import pandas as pd
data = {
    "Name": ["Ali", "Ahmed", "Usman", "Hamza", "Bilal"],
    "Marks": [85, 72, 91, 68, 55],
    "Age": [18, 17, 18, 19, 17],
    "Class": ["12th", "11th", "12th", "11th", "12th"]
}
df = pd.DataFrame(data)
#(1) : 
print(df.loc[2,"Marks"])
df.loc[2,"Marks"]= 99
print(df)
df["Result"] = "Pass"
df["Total Marks "] = df["Marks"] + 5
df = df.drop[3,axis=0]
print(df)
#(2) : 
