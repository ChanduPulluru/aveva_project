import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.multioutput import MultiOutputRegressor
from xgboost import XGBRegressor


data = pd.read_excel("data/batch_production_data.xlsx")

targets = [
    "Hardness",
    "Friability",
    "Dissolution_Rate",
    "Content_Uniformity"
]

X = data.drop(columns=targets + ["Batch_ID"], errors="ignore")
y = data[targets]


X_train,X_test,y_train,y_test = train_test_split(
    X,y,test_size=0.2,random_state=42
)


scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)


model = MultiOutputRegressor(
    XGBRegressor(n_estimators=500,max_depth=6)
)

model.fit(X_train,y_train)


joblib.dump(model,"quality_model.pkl")
joblib.dump(scaler,"quality_scaler.pkl")

print("Quality model trained")