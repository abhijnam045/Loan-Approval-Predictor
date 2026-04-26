import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

df = pd.read_csv("loan_data.csv")

# Quick label encoding
df = df.apply(lambda col: col.astype("category").cat.codes)

X = df.drop("loan_status", axis=1)
y = df["loan_status"]

model = DecisionTreeClassifier(max_depth=5)
model.fit(X, y)

plt.figure(figsize=(20,10))
plot_tree(model, filled=True)
plt.show()
