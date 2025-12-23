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

print(pf1)

print(pf2)

print(pf3)

print(pf4)

print(pd.concat([pf1,pf2], axis=1) )