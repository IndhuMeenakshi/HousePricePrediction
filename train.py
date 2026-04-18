import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler

print("Training started...")

# Load dataset
df = pd.read_csv("india_housing_prices.csv")

# Select important columns
df = df[["Size_in_SqFt", "BHK", "City", "Price_in_Lakhs"]]

# Drop missing values
df = df.dropna()

# Convert city to numbers
df = pd.get_dummies(df)

# Split features & target
X = df.drop("Price_in_Lakhs", axis=1)
y = df["Price_in_Lakhs"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scale data
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train model (Advanced)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Model trained successfully!")

# Save files
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(X.columns, open("columns.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))

print("✅ All files saved: model.pkl, columns.pkl, scaler.pkl")