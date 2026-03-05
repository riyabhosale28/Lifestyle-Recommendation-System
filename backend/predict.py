# import numpy as np
# import joblib
# import os
# from recommendation import generate_recommendations
# BASE_DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# model_path=os.path.join(BASE_DIR,"model","stress_model.pkl")
# scaler_path=os.path.join(BASE_DIR,"model","scaler.pkl")
# model=joblib.load(model_path)
# scaler=joblib.load(scaler_path)
# user_input={
#     "Daily_Phone_Hours":8.5,
#     "Social_Media_Hours":4.0,
#     "Weekend_Screen_Time_Hours":9.0,
#     "Sleep_Hours":5.5,
#     "App_Usage_Count":40,
#     "Caffeine_Intake_Cups":4
#     }
# data=np.array([list(user_input.values())])
# data_scaled=scaler.transform(data)

# predicted_stress=model.predict(data_scaled)[0]
# recommendations=generate_recommendations(
#     screen=user_input['Daily_Phone_Hours'],
#     sleep=user_input["Sleep_Hours"],
#     caffeine=user_input["Caffeine_Intake_Cups"],
#     stress=predicted_stress
# )
# print("Predicted Stress Level:",predicted_stress)
# print("Lifestyle Recommendations:")
# for r in recommendations:
#     print("-",r)

# import numpy as np
# import pandas as pd
# import joblib
# import os

# from recommendation import generate_recommendations

# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# model = joblib.load(os.path.join(BASE_DIR, "model", "stress_model.pkl"))
# scaler = joblib.load(os.path.join(BASE_DIR, "model", "scaler.pkl"))

# # Sample user input
# user_input = {
#     "Daily_Phone_Hours": 8.0,
#     "Social_Media_Hours": 4.0,
#     "Weekend_Screen_Time_Hours": 9.0,
#     "Sleep_Hours": 5.5,
#     "App_Usage_Count": 35,
#     "Caffeine_Intake_Cups": 4
# }

# df = pd.DataFrame([user_input])
# scaled = scaler.transform(df)

# prediction = model.predict(scaled)[0]

# stress_label = "High Stress" if prediction == 1 else "Normal Stress"

# recommendations = generate_recommendations(
#     screen=user_input["Daily_Phone_Hours"],
#     sleep=user_input["Sleep_Hours"],
#     caffeine=user_input["Caffeine_Intake_Cups"],
#     stress=prediction
# )

# print("Predicted Stress Level:", stress_label)
# print("Recommendations:")
# for r in recommendations:
#     print("-", r)


# import joblib
# import numpy as np
# import os

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# model = joblib.load(os.path.join(BASE_DIR, "..", "model", "stress_model.pkl"))
# scaler = joblib.load(os.path.join(BASE_DIR, "..", "model", "scaler.pkl"))

# def predict_stress(user_data):
#     data = np.array(user_data).reshape(1, -1)
#     data_scaled = scaler.transform(data)
#     return model.predict(data_scaled)[0]

import joblib
import pandas as pd

model = joblib.load("../model/stress_model.pkl")
scaler = joblib.load("../model/scaler.pkl")


user_input = {
    "Age": 22,
    "Gender": 1,
    "Occupation": 0,
    "Device": 1,
    "Productivity": 2,
    "Daily_Phone_Hours": 8,
    "Social_Media_Hours": 4,
    "Weekend_Screen_Time_Hours": 9,
    "Sleep_Hours": 5,
    "App_Usage_Count": 30,
    "Caffeine_Intake_Cups": 3
}

df = pd.DataFrame([user_input])

scaled = scaler.transform(df)

prediction = model.predict(scaled)

print("Prediction:", prediction)