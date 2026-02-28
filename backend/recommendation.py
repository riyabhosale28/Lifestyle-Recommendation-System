# def generate_recommendations(screen, sleep, caffeine, stress):
#     recommendations = []

#     if screen > 7:
#         recommendations.append("Reduce screen time to less than 6 hours per day.")

#     if sleep < 6:
#         recommendations.append("Improve sleep duration to 7–8 hours.")

#     if caffeine > 3:
#         recommendations.append("Reduce caffeine intake.")

#     if stress == 1:
#         recommendations.append("Practice meditation and regular physical exercise.")
#         recommendations.append("Take short breaks from digital devices.")

#     if not recommendations:
#         recommendations.append("Your lifestyle habits are healthy. Keep it up!")

#     return recommendations  

def lifestyle_recommendation(stress_level):
    if stress_level>=8:
        return[
            "Reduce social media usage",
            "Sleep at least 7-8 hours",
            "Limit caffeine intake",
            "practice meditation or yoga",
            "Avoid excessive weekend screen time"
        ]
    elif stress_level>=5:
        return[
            "Maintain balanced phone usage",
            "Increase physical activity",
            "Follow fixed sleep schedule"
        ]
    else:
        return[
             "Your lifestyle is healthy",
            "Maintain current habits",
            "Continue balanced screen usage"
        ]