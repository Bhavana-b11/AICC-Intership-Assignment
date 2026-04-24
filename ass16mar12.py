from sklearn import tree

# Step 1: Create dataset (Weather, Holiday, Homework → Play Outside?)
# Encoding: Weather (1=Good, 0=Bad), Holiday (1=Yes, 0=No), Homework (1=Yes, 0=No)
# Output: Play Outside (1=Yes, 0=No)

X = [
    [1, 1, 0],  # Good weather, holiday, no homework → Play
    [1, 0, 0],  # Good weather, not holiday, no homework → Play
    [1, 0, 1],  # Good weather, not holiday, homework → No Play
    [0, 1, 0],  # Bad weather, holiday, no homework → No Play
    [0, 0, 1],  # Bad weather, not holiday, homework → No Play
]

y = [1, 1, 0, 0, 0]  # Labels (Play=1, No Play=0)

# Step 2: Train decision tree
clf = tree.DecisionTreeClassifier()
clf = clf.fit(X, y)

# Step 3: Predict new scenario
# Example: Good weather, holiday, homework pending
prediction = clf.predict([[1, 1, 1]])
print("Prediction (1=Play, 0=No Play):", prediction[0])

# Step 4: Export tree rules
tree_rules = tree.export_text(clf, feature_names=["Weather", "Holiday", "Homework"])
print("\nDecision Tree Rules:\n")
print(tree_rules)
