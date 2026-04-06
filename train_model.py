import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.tree import DecisionTreeRegressor
import joblib

data = pd.read_csv("merged.csv")
x = data[["AirTemp", "Press", "UMR"]]
y = data[["NO", "NO2", "O3", "PM10"]]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42)

scaler = RobustScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)
joblib.dump(scaler, 'scaler.joblib')

print("Analysis of parameters:")
print("-" * 60)

criterion = ["squared_error", "absolute_error", "friedman_mse"]
depths = [5, 10, None]
features = ["sqrt", "log2", None]
min_leafs = [1, 5, 20]

for c in criterion:
    for d in depths:
        for f in features:
            for m in min_leafs:
                model_test = DecisionTreeRegressor(
                    max_depth=d, 
                    max_features=f, 
                    min_samples_leaf=m, 
                    random_state=42,
                    criterion=c
                )
            
                model_test.fit(x_train_scaled, y_train)
                score = model_test.score(x_test_scaled, y_test)
            
                print(f"Depth: {str(d):<4}; Features: {str(f):<5}; MinLeaf: {str(m):<2}; Criterion: {str(c):<15} = Score: {score:.4f}")

print("-" * 60)

final_model = DecisionTreeRegressor(
    max_depth=10, 
    max_features=None, 
    min_samples_leaf=20, 
    random_state=42,
    criterion="squared_error"
)

final_model.fit(x_train_scaled, y_train)

joblib.dump(final_model, 'model.joblib')
print("Final model has been saved to 'model.joblib'!")