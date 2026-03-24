from App.database import SessionLocal
from App.utils.prediction_ml_training_data import build_training_dataframe
from App.services.ml_pipeline import train_and_save_model

def run_training():
    db = SessionLocal()
    print("build training datasets")
    df = build_training_dataframe(db)

    print("Training Model")
    train_and_save_model(df)

    print("Training Complete")
    db.close()

if __name__=="__main__":
    run_training()