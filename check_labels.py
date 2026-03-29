import joblib

label_encoder = joblib.load("C:/Users/Lenovo/blockchain-attack-detection/models/label_encoder.pkl")
print("Label classes:", label_encoder.classes_)
