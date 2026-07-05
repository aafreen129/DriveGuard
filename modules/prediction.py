import random

def predict_driver():

    status=random.choice(["ALERT","DROWSY"])

    if status=="ALERT":

        fatigue=random.randint(10,35)

        confidence=random.randint(92,99)

        recommendation="Driver is attentive."

    else:

        fatigue=random.randint(70,95)

        confidence=random.randint(90,99)

        recommendation="Please stop the vehicle and take rest."

    return status,fatigue,confidence,recommendation