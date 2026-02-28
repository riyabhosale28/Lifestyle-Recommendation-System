# from flask import Flask, request, jsonify,send_from_directory
# from flask_cors import CORS
# from predict import predict_stress
# from recommendation import lifestyle_recommendation

# app = Flask(__name__)
# CORS(app)   # allow frontend requests
# @app.route("/")
# def home():
#     return send_from_directory("../frontend","index.html")


# @app.route("/predict", methods=["POST"])
# def predict():
#     data = request.json

#     user_data = [
#         data["age"],
#         data["gender"],
#         data["occupation"],
#         data["device"],
#         data["phone"],
#         data["social"],
#         data["productivity"],
#         data["sleep"],
#         data["apps"],
#         data["caffeine"],
#         data["weekend"]
#     ]

#     stress = int(predict_stress(user_data))
#     tips = lifestyle_recommendation(stress)

#     return jsonify({
#         "stress_level": stress,
#         "recommendations": tips
#     })

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from predict import predict_stress
from recommendation import lifestyle_recommendation

app = Flask(__name__)
CORS(app)
def get_stress_label(stress):
    if stress <= 3:
        return "Low"
    elif stress <= 5:
        return "Medium"
    elif stress <= 7:
        return "Moderate"
    else:
        return "High"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    user_data = [
        data["age"],
        data["gender"],
        data["occupation"],
        data["device"],
        data["phone"],
        data["social"],
        data["productivity"],
        data["sleep"],
        data["apps"],
        data["caffeine"],
        data["weekend"]
    ]

    stress = int(predict_stress(user_data))
    stress=max(1,min(stress,5))
    tips = lifestyle_recommendation(stress)
    stress_label=get_stress_label(stress)

    return jsonify({
        "stress_level": stress,
        "stress_label":stress_label,
        "recommendations": tips
    })

if __name__ == "__main__":
    app.run(debug=True)