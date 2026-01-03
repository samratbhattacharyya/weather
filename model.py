
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("Crop_data.csv")

X = data[['N','P','K','temperature','humidity','ph','rainfall']]
y = data['crop']

model = RandomForestClassifier()
model.fit(X, y)

def recommend_crop(inputs):
    return model.predict([inputs])[0]
