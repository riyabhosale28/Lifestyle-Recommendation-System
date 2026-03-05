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

# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder,StandardScaler

# def load_and_preprocess(path):
#     df=pd.read_csv(path)

#     df.drop("User_ID",axis=1,inplace=True)

#     le_gender=LabelEncoder()
#     le_occupation=LabelEncoder()
#     le_device=LabelEncoder()

#     df["Gender"]=le_gender.fit_transform(df["Gender"])
#     df["Occupation"]=le_occupation.fit_transform(df["Occupation"])
#     df["Device_Type"]=le_device.fit_transform(df["Device_Type"])

#     x=df.drop("Stress_Level",axis=1)
#     y=df["Stress_Level"]

#     scaler=StandardScaler()
#     x_scaled=scaler.fit_transform(x)

#     x_train,x_test,y_train,y_test=train_test_split(
#         x_scaled,y,test_size=0.2,random_state=42,stratify=y
#     )

#     return x_train,x_test,y_train,y_test,scaler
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

#     # Convert stress level to binary
#     # High stress >=6
#     y = data["Stress_Level"].apply(lambda x: 1 if x >= 6 else 0)

#     scaler = StandardScaler()
#     X_scaled = scaler.fit_transform(X)

#     return X_scaled, y, scaler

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

#     # Correct binary target
#     y = data["Stress_Level"].apply(lambda x: 1 if x >= 4 else 0)

#     scaler = StandardScaler()
#     X_scaled = scaler.fit_transform(X)

#     return X_scaled, y, scaler


# import pandas as pd
# from sklearn.preprocessing import StandardScaler, LabelEncoder

# def load_and_preprocess(path):

#     data = pd.read_csv(path)

#     # Encode categorical columns
#     label_encoders = {}

#     categorical_cols = ["Gender", "Occupation", "Device_Type"]

#     for col in categorical_cols:
#         le = LabelEncoder()
#         data[col] = le.fit_transform(data[col])
#         label_encoders[col] = le


#     # Features including new ones
#     features = [
#         "Age",
#         "Gender",
#         "Occupation",
#         "Device_Type",
#         "Work_Productivity_Score",
#         "Daily_Phone_Hours",
#         "Social_Media_Hours",
#         "Sleep_Hours",
       
#     ]

#     X = data[features]

#     # Binary stress classification
#     y = data["Stress_Level"].apply(lambda x: 1 if x >= 4 else 0)

#     scaler = StandardScaler()
#     X_scaled = scaler.fit_transform(X)

#     return X_scaled, y, scaler


# import pandas as pd
# from sklearn.preprocessing import StandardScaler, LabelEncoder


# def load_and_preprocess(path):

#     # Load dataset
#     data = pd.read_csv(path)

#     # Encode categorical columns
#     categorical_cols = ["Gender", "Occupation", "Device_Type"]

#     for col in categorical_cols:
#         le = LabelEncoder()
#         data[col] = le.fit_transform(data[col])

#     # ---------- Feature Engineering ----------
#     data["Screen_Time_Total"] = (
#         data["Daily_Phone_Hours"] + data["Social_Media_Hours"]
#     )

#     data["Sleep_Deficit"] = 8 - data["Sleep_Hours"]

#     data["Digital_Intensity"] = (
#         data["Daily_Phone_Hours"] * data["Work_Productivity_Score"]
#     )
#     # ----------------------------------------

#     features = [
#         "Age",
#         "Gender",
#         "Occupation",
#         "Device_Type",
#         "Work_Productivity_Score",
#         "Daily_Phone_Hours",
#         "Social_Media_Hours",
#         "Sleep_Hours",
#         "Screen_Time_Total",
#         "Sleep_Deficit",
#         "Digital_Intensity"
#     ]

#     X = data[features]

#     # Binary classification for stress
#     y = data["Stress_Level"].apply(lambda x: 1 if x >= 4 else 0)

#     # Scale features
#     scaler = StandardScaler()
#     X_scaled = scaler.fit_transform(X)

#     return X_scaled, y, scaler


import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder


def load_and_preprocess(path):

    data = pd.read_csv(path)

    # Encode categorical columns
    categorical_cols = ["Gender", "Occupation", "Device_Type"]

    for col in categorical_cols:
        le = LabelEncoder()
        data[col] = le.fit_transform(data[col])

    features = [
        "Age",
        "Gender",
        "Occupation",
        "Device_Type",
        "Daily_Phone_Hours",
        "Social_Media_Hours",
        "Work_Productivity_Score",
        "Sleep_Hours"
    ]

    X = data[features]

    # Binary stress classification
    y = data["Stress_Level"].apply(lambda x: 1 if x >= 4 else 0)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, scaler