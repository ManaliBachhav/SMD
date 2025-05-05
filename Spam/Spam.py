
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv('spam.tsv', sep="\t")

hamDf = df[df['label']=="ham"]
spamDf = df[df['label']=="spam"]

hamDf = hamDf.sample(spamDf.shape[0])

finalDf = pd.concat([hamDf, spamDf], ignore_index=True)

X_train, X_test, Y_train, Y_test = train_test_split(finalDf['message'], finalDf['label'], test_size=0.2,random_state=0, shuffle=True, stratify=finalDf['label'])

# Pipeline
# RandomForest classifier ka use kiya hai 
# model = Pipeline([('tfidf', TfidfVectorizer()), ('model', RandomForestClassifier(n_estimators = 100, n_jobs = -1))])

# ab ye model me hmne svc means support vector classifier ka use kiya hai 

model = Pipeline([('tfidf', TfidfVectorizer()), ('model', SVC(C = 1000, gamma='auto'))])


model.fit(X_train, Y_train)
Y_pred = model.predict(X_test)

# print(confusion_matrix(Y_test, Y_pred))
# print(classification_report(Y_test, Y_pred))
# print(accuracy_score(Y_test, Y_pred))

# print(model.predict(["Congratulations! You've won a ₹10,00,000 lottery. Click here to claim now!"]))

print(accuracy_score(Y_test, Y_pred))

joblib.dump(model, "mySVCModel1.pkl")