import numpy as np
import pandas as pd

pf1 = pd.DataFrame(data= 1,
                   columns=['A','B','C','D'],
                   index=[0,1,2,3])

pf2 = pd.DataFrame(data= 2 ,
                   columns=['E','F','G','H'],
                   index=[0,1,2,3])

pf3 = pd.DataFrame(data= 3,
                   columns=['I','J','K','L'],
                   index=[0,1,2,3])

pf4 = pd.DataFrame(data= 4,
                   columns=['A','B','C','D'],
                   index=[4,5,6,7])

#print(pd.concat([pf1,pf2], axis=1) )

df_1 = pd.DataFrame({'key': ['K0', 'K1', 'K2', 'K3'],
                     'A': ['A0', 'A1', 'A2', 'A3'],
                     'B': ['B0', 'B1', 'B2', 'B3']})
   
df_2 = pd.DataFrame({'key': ['K0', 'K1', 'K2', 'K4'],
                          'C': ['C0', 'C1', 'C2', 'C4'],
                          'D': ['D0', 'D1', 'D2', 'D4']})

#print(df_1)

#print(df_2)

#print((pd.merge(df_1, df_2, how='left', on='key')))

#print(pd.merge(df_1, df_2, how='right', on='key'))

#print(pd.merge(df_1, df_2, how='outer', on='key'))

data = {'Product':['Bread','Bread','Milk','Milk','Milk','Butter','Butter','Butter'],
        'Person':['Anna','Anna','Brian','John','John','Carl','Sarah','Anna'],
        'Sales':[200,120,340,124,243,350,500,240],
        'Quantity':[3,5,3,8,2,7,5,4],
        'Margin':[100,20,280,50,100,67,300,200]}

df = pd.DataFrame(data)
#print(df)

by_group = df.groupby(by=['Product'])

for product, frame in by_group:
  print(f"Entries for '{product}' ")
  print("------------------------")
  print(f"{frame} \n\n")

