import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("Mumbai House Prices.csv")

# Show dataset
print(df.head())

# Remove missing values
df = df.dropna()

# Convert Lakhs to Crores
def convert_price(row):
    if row['price_unit'] == 'L':
        return row['price'] / 100
    return row['price']

df['price'] = df.apply(convert_price, axis=1)

# Encode text columns
encoder_region = LabelEncoder()
encoder_type = LabelEncoder()

df['region'] = encoder_region.fit_transform(df['region'])
df['type'] = encoder_type.fit_transform(df['type'])

# Features (inputs)
X = df[['bhk', 'type', 'area', 'region']]

# Target (output)
y = df['price']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)

print("\nModel Accuracy:", accuracy)

# Example prediction
# 2 BHK apartment
# 850 sqft
# Andheri West

region_value = encoder_region.transform(['Andheri West'])[0]
type_value = encoder_type.transform(['Apartment'])[0]

prediction = model.predict([[2, type_value, 850, region_value]])

print("\nPredicted House Price (Crores):", prediction[0])