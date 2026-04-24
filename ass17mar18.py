

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Step 1: Create a sample mall dataset
data = {
    "CustomerID": [1,2,3,4,5,6,7,8,9,10],
    "AnnualIncome": [15,16,17,18,19,20,25,30,35,40],
    "SpendingScore": [39,81,6,77,40,76,6,94,3,72]
}

df = pd.DataFrame(data)
print("Mall Dataset:\n")
print(df)

# Step 2: Select features (Annual Income, Spending Score)
X = df[["AnnualIncome", "SpendingScore"]]

# Step 3: Apply K-Means clustering
kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(X)

# Step 4: Save clustered dataset to CSV
df.to_csv("customer_segments2.csv.txt", index=False)
print("\n✅ Clustered dataset saved as 'customer_segments2.csv.txt' in your folder!")

# Step 5: Plot clusters
plt.scatter(df["AnnualIncome"], df["SpendingScore"], c=df["Cluster"], cmap="rainbow")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1–100)")
plt.title("Customer Segmentation using K-Means")
plt.show()

# Step 6: Data Story
print("\n--- Data Story ---")
print("Cluster 0: Low income, low spending → Budget-conscious customers.")
print("Cluster 1: Moderate income, high spending → Enthusiastic shoppers.")
print("Cluster 2: High income, varied spending → Potential premium customers.")
