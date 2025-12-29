import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression




iris = load_iris(as_frame=True)

df = iris.frame
df = pd.DataFrame(df)
X= df.iloc[:,0:4]
y = df.iloc[:,-1]
X_test,X_train,y_test,y_train = train_test_split(X,y,random_state=20)

lr = LogisticRegression()
lr.fit(X_train,y_train)

def find(val):
    y_pred = lr.predict(val)
    return y_pred