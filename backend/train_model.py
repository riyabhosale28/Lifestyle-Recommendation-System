# import os 
# from sklearn.model_selection import train_test_split,cross_val_score
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score,classification_report
# import joblib
# from data_preprocessing import load_and_preprocess
# BASE_DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# data_path=os.path.join(BASE_DIR,"data","Lifestyle_data.csv")
# model_dir=os.path.join(BASE_DIR,"model")
# os.makedirs(model_dir,exist_ok=True)

# x,y,scaler=load_and_preprocess(data_path)

# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42,stratify=y)

# model=RandomForestClassifier(n_estimators=300,max_depth=12,min_samples_split=5,class_weight="balanced",random_state=42,n_jobs=-1)
# model.fit(x_train,y_train)

# y_pred=model.predict(x_test)
# print("Model Accuracy:",accuracy_score(y_test,y_pred))

# print("\nClassification Report:\n",classification_report(y_test,y_pred))
# cv_scores=cross_val_score(model,x,y,cv=5)
# print("Cross-Validation Accuracy:",cv_scores.mean())

# joblib.dump(model,os.path.join(model_dir,"stress_model.pkl"))
                                     
# joblib.dump(scaler,os.path.join(model_dir,"scaler.pkl"))

# print("Model saved succesfully.")


# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score,classification_report
# import joblib
# from data_preprocessing import load_and_preprocess


# x_train,x_test,y_train,y_test,scaler=load_and_preprocess(
#     "../data/Lifestyle_data.csv"
# )

# model=RandomForestClassifier(
#     n_estimators=300,
#     max_depth=18,
#     random_state=42,
#     class_weight="balanced"
# )

# model.fit(x_train,y_train)

# y_pred=model.predict(x_test)

# accuracy=accuracy_score(y_test,y_pred)
# print("Model accuracy:",accuracy)
# print(classification_report(y_test,y_pred))

# joblib.dump(model,"../model/stress_model.pkl")
# joblib.dump(scaler,"../model/scaler.pkl")

# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score, classification_report
# from sklearn.model_selection import train_test_split
# import joblib

# from data_preprocessing import load_and_preprocess


# # Load and preprocess data
# X, y, scaler = load_and_preprocess("../data/Lifestyle_data.csv")


# # Split dataset
# x_train, x_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42,
#     stratify=y
# )


# # Train model
# model = RandomForestClassifier(
#     n_estimators=300,
#     max_depth=18,
#     random_state=42,
#     class_weight="balanced"
# )

# model.fit(x_train, y_train)


# # Predict
# y_pred = model.predict(x_test)


# # Evaluation
# accuracy = accuracy_score(y_test, y_pred)
# print("Model accuracy:", accuracy)
# print(classification_report(y_test, y_pred))


# # Save model
# joblib.dump(model, "../model/stress_model.pkl")
# joblib.dump(scaler, "../model/scaler.pkl")


# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score, classification_report
# from sklearn.model_selection import train_test_split
# import joblib

# from data_preprocessing import load_and_preprocess


# X, y, scaler = load_and_preprocess("../data/Lifestyle_data.csv")

# x_train, x_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42,
#     stratify=y
# )

# model = RandomForestClassifier(
#     n_estimators=500,
#     max_depth=20,
#     min_samples_split=5,
#     min_samples_leaf=2,
#     random_state=42
# )

# model.fit(x_train, y_train)

# y_pred = model.predict(x_test)

# accuracy = accuracy_score(y_test, y_pred)

# print("Model accuracy:", accuracy)
# print(classification_report(y_test, y_pred))

# joblib.dump(model, "../model/stress_model.pkl")
# joblib.dump(scaler, "../model/scaler.pkl")


# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score, classification_report
# from sklearn.model_selection import train_test_split
# import joblib

# from data_preprocessing import load_and_preprocess


# # Load dataset
# X, y, scaler = load_and_preprocess("../data/Lifestyle_data.csv")


# # Split dataset
# x_train, x_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42,
#     stratify=y
# )


# # Improved model
# model = RandomForestClassifier(
#     n_estimators=600,
#     max_depth=25,
#     min_samples_split=5,
#     min_samples_leaf=2,
#     random_state=42
# )

# model.fit(x_train, y_train)


# # Predictions
# y_pred = model.predict(x_test)


# # Evaluation
# accuracy = accuracy_score(y_test, y_pred)

# print("Model accuracy:", accuracy)
# print(classification_report(y_test, y_pred))


# # Save model
# joblib.dump(model, "../model/stress_model.pkl")
# joblib.dump(scaler, "../model/scaler.pkl")

# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score, classification_report
# from sklearn.model_selection import train_test_split
# import joblib
# import pandas as pd

# from data_preprocessing import load_and_preprocess


# # Load dataset
# X, y, scaler = load_and_preprocess("../data/Lifestyle_data.csv")


# # Train-test split
# x_train, x_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     stratify=y,
#     random_state=42
# )


# # Improved RandomForest model
# model = RandomForestClassifier(
#     n_estimators=800,
#     max_depth=25,
#     min_samples_split=4,
#     min_samples_leaf=2,
#     bootstrap=True,
#     random_state=42
# )


# # Train model
# model.fit(x_train, y_train)


# # Predictions
# y_pred = model.predict(x_test)


# # Evaluation
# accuracy = accuracy_score(y_test, y_pred)

# print("Model Accuracy:", accuracy)
# print("\nClassification Report:\n")
# print(classification_report(y_test, y_pred))


# # Save model
# joblib.dump(model, "../model/stress_model.pkl")
# joblib.dump(scaler, "../model/scaler.pkl")

# print("\nModel saved successfully.")


# # ---------- Feature Importance ----------
# importances = model.feature_importances_

# feature_names = [
#     "Age",
#     "Gender",
#     "Occupation",
#     "Device_Type",
#     "Work_Productivity_Score",
#     "Daily_Phone_Hours",
#     "Social_Media_Hours",
#     "Sleep_Hours",
#     "Screen_Time_Total",
#     "Sleep_Deficit",
#     "Digital_Intensity"
# ]

# importance_df = pd.DataFrame({
#     "Feature": feature_names,
#     "Importance": importances
# }).sort_values(by="Importance", ascending=False)

# print("\nFeature Importance:\n")
# print(importance_df)


from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
import joblib

from data_preprocessing import load_and_preprocess


# Load dataset
X, y, scaler = load_and_preprocess("../data/Lifestyle_data.csv")


# Train test split
x_train, x_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Simple but strong model
model = RandomForestClassifier(
    n_estimators=500,
    max_depth=20,
    random_state=42
)

model.fit(x_train, y_train)


# Prediction
y_pred = model.predict(x_test)


# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)
print(classification_report(y_test, y_pred))


# Save model
joblib.dump(model, "../model/stress_model.pkl")
joblib.dump(scaler, "../model/scaler.pkl")

print("Model saved successfully.")