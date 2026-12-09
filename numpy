import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Step 1: Input Experimental Data with consistent lengths
data = {
    'Cutting_Speed': [100, 120, 140, 160, 180, 200, 220, 240],
    'Feed_Rate': [0.10, 0.15, 0.10, 0.20, 0.25, 0.20, 0.15, 0.10],
    'Depth_of_Cut': [0.5, 0.5, 1.0, 1.0, 1.5, 1.5, 1.0, 0.5],
    'Surface_Roughness': [1.25, 1.45, 1.15, 1.80, 2.10, 1.75, 1.40, 1.10]
}

df = pd.DataFrame(data)
print("\nSample Data:\n", df)

# Step 2: Define Input and Output
X = df[['Cutting_Speed', 'Feed_Rate', 'Depth_of_Cut']]
y = df['Surface_Roughness']

# Step 3: Normalize the Data
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# Step 4: Split into Train & Test
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.25, random_state=42)

# Step 5: Create and Train ANN
model = MLPRegressor(hidden_layer_sizes=(6,),  # One hidden layer with 6 neurons
                     activation='relu',
                     solver='adam',
                     max_iter=1000,
                     random_state=42)
model.fit(X_train, y_train)

# Step 6: Predict and Evaluate
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nActual Surface Roughness:", np.round(y_test.values, 3))
print("Predicted Surface Roughness:", np.round(y_pred, 3))
print("\nMean Squared Error (MSE):", round(mse, 4))
print("R² Score:", round(r2, 4))

# Step 7: Predict for New Conditions
new_data = pd.DataFrame({
    'Cutting_Speed': [150, 210],
    'Feed_Rate': [0.18, 0.22],
    'Depth_of_Cut': [1.0, 1.5]
})

new_scaled = scaler.transform(new_data)
new_pred = model.predict(new_scaled)

print("\nPredicted Surface Roughness for New Conditions:")
print(pd.DataFrame({
    'Cutting_Speed': new_data['Cutting_Speed'],
    'Feed_Rate': new_data['Feed_Rate'],
    'Depth_of_Cut': new_data['Depth_of_Cut'],
    'Predicted_Ra': np.round(new_pred, 3)
}))
