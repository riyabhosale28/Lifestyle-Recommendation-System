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


from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,classification_report
import joblib
from data_preprocessing import load_and_preprocess


x_train,x_test,y_train,y_test,scaler=load_and_preprocess(
    "../data/Lifestyle_data.csv"
)

model=RandomForestClassifier(
    n_estimators=300,
    max_depth=18,
    random_state=42,
    class_weight="balanced"
)

model.fit(x_train,y_train)

y_pred=model.predict(x_test)

accuracy=accuracy_score(y_test,y_pred)
print("Model accuracy:",accuracy)
print(classification_report(y_test,y_pred))

joblib.dump(model,"../model/stress_model.pkl")
joblib.dump(scaler,"../model/scaler.pkl")