
# all about how to handle missing Data in DataFrame
  
#   Fill Data Using fillna() ........
# (1) :  import pandas as pd

# d = {
#     'First Score': [100, 90, pd.NaT, 95],
#     'Second Score': [30, 45, 56, pd.NaT],
#     'Third Score': [pd.NaT, 40, 80, 98]
# }
# df = pd.DataFrame(d)
# df = df.fillna('Aimi')
# print(df)

# Fill Data Using Dropna ()
import pandas as pd
import numpy as np
# dict = {'First Score': [100, 90, np.nan, 95],
#         'Second Score': [30, np.nan, 45, 56],
#         'Third Score': [52, 40, 80, 98],
#         'Fourth Score': [np.nan, np.nan, np.nan, 65]}
# df = pd.DataFrame(dict)
# print(df.dropna())

# dict = {'First Score': [100, np.nan, np.nan, 95],
#         'Second Score': [30, np.nan, 45, 56],
#         'Third Score': [52, np.nan, 80, 98],
#         'Fourth Score': [np.nan, np.nan, np.nan, 65]}
# df = pd.DataFrame(dict)

# print(df.dropna(how='all'))


# Fill Data Using isna()

# import pandas as pd
# import numpy as np
# data = {'Name': ['Amit', 'Sita', np.nan, 'Raj'],
#         'Age': [25, np.nan, 22, 28]}
# df = pd.DataFrame(data)
# print(df.isna())


# Fill Data Using notna()
# import pandas as pd
# import numpy as np
# data = {
#     "Name": [np.nan, "Ahmed", "Usman"],
#     "Marks": [85, np.nan, np.nan]
# }
# df = pd.DataFrame(data)
# print(df.notna())