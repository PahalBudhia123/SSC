import joblib 
import pandas as pd 
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from App.utils.ml_cylindrical import add_cyclical_features

def train_and_save_model(df:pd.DataFrame, model_path="purchase_gap_model.pkl"):
    if "next_gap" not in df.columns:
        raise ValueError("Dataset must contain 'next_gap' column")
    
    x = df.drop(columns=["next_gap"])
    y = df["next_gap"]

    x_train ,x_test,y_train,y_test = train_test_split(x,y ,test_size=0.2,random_state=42)
    
    pipeline = Pipeline([
        ("cyclical encoding" , FunctionTransformer(add_cyclical_features,validate=False)),
        ("imputer" , SimpleImputer(strategy="median")),
        ("model", RandomForestRegressor(
            n_estimators=200,
            random_state=42,
            n_jobs=-1
        ))
    ])

    pipeline.fit(x_train,y_train)

    predictions = pipeline.predict(x_test)
    mae = mean_absolute_error(y_test,predictions)

    print(f"Model MAE: {mae:.2f} days")

    joblib.dump(pipeline,model_path)

    print("Model saved sucessfully")
    return pipeline

def load_model():
    return joblib.load("purchase_gap_model.pkl")

def predict_next_gap(pipeline,row_dict):
    df = pd.DataFrame([row_dict])
    predicted_days = pipeline.predict(df)[0]
    return max(1,int(round(predicted_days)))