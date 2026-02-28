# import os
# import pandas as pd
# from sklearn.preprocessing import StandardScaler

# def load_and_preprocess(relative_path):
#     base_dir=os.path.dirname(__file__)
#     file_path=os.path.join(base_dir,relative_path)
#     data=pd.read_csv(file_path)
    
#     features=[
#         'Daily_Phone_Hours',
#         'Social_Media_Hours',
#         'Weekend_Screen_Time_Hours',
#         'Sleep_Hours',
#         'App_Usage_Count',
#         'Caffeine_Intake_Cups'
#     ]
#     x=data[features]
#     y=data['Stress_Level']

#     def stress_category(level):
#         if level <=3:
#             return 'Low'
#         elif level <=6:
#             return 'Medium'
#         else:
#             return 'High'
        
#     y=y.apply(stress_category)
#     scaler=StandardScaler()
#     x_scaled=scaler.fit_transform(x)

#     return x_scaled,y,scaler    


# import pandas as pd
# from sklearn.preprocessing import StandardScaler

# def load_and_preprocess(path):
#     data = pd.read_csv(path)

#     features = [
#         "Daily_Phone_Hours",
#         "Social_Media_Hours",
#         "Weekend_Screen_Time_Hours",
#         "Sleep_Hours",
#         "App_Usage_Count",
#         "Caffeine_Intake_Cups"
#     ]

#     X = data[features]

#     # ✅ Binary target:
#     # High Stress (4,5) -> 1
#     # Not High Stress (1,2,3) -> 0
#     y = data["Stress_Level"].apply(lambda x: 1 if x >= 4 else 0)

#     scaler = StandardScaler()
#     X_scaled = scaler.fit_transform(X)

#     return X_scaled, y, scaler

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,StandardScaler

def load_and_preprocess(path):
    df=pd.read_csv(path)

    df.drop("User_ID",axis=1,inplace=True)

    le_gender=LabelEncoder()
    le_occupation=LabelEncoder()
    le_device=LabelEncoder()

    df["Gender"]=le_gender.fit_transform(df["Gender"])
    df["Occupation"]=le_occupation.fit_transform(df["Occupation"])
    df["Device_Type"]=le_device.fit_transform(df["Device_Type"])

    x=df.drop("Stress_Level",axis=1)
    y=df["Stress_Level"]

    scaler=StandardScaler()
    x_scaled=scaler.fit_transform(x)

    x_train,x_test,y_train,y_test=train_test_split(
        x_scaled,y,test_size=0.2,random_state=42,stratify=y
    )

    return x_train,x_test,y_train,y_test,scaler