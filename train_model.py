import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

data = {'cat1':[50,60,70,80,90],'cat2':[55,65,75,85,95],'model':[52,68,78,88,96]}
df = pd.DataFrame(data)

X = df[['cat1','cat2']]
y = df['model']

model = RandomForestRegressor()
model.fit(X,y)

pickle.dump(model, open("model.pkl","wb"))
