import requests
import json
from datetime import datetime
import os

GENDER = "male"
WEIGHT_KG = "98"
HEIGHT_CM = "175"
AGE = "20"


APP_ID = os.environ["NT_APP_ID"]
APP_KEY = os.environ["NT_APP_KEY"]


BASIC_HEADER = f"Basic {os.environ['TOKEN']}"


host_domain = "https://trackapi.nutritionix.com"
end_point_nutrient = f"{host_domain}/v2/natural/exercise"
end_point_sheety = os.environ["SHEET_ENDPOINT"]

exercise_text = input("Tell me which exercise you did: ")


headers = {
    "x-app-id": APP_ID,
    "x-app-key": APP_KEY,
}

headers_sheety = {
    "Authorization": BASIC_HEADER,
}


parameters = {
    "query": exercise_text,
    "gender": GENDER,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE
}


response = requests.post(url=end_point_nutrient,json =parameters, headers=headers)
result = response.json()
print(json.dumps(result, indent=2, ensure_ascii=False))
# Ran 2 miles and walked for 3Km

today_date = datetime.now().strftime("%d/%m/%Y")
now_time = datetime.now().strftime("%X")

for exercise in result["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

    sheet_response = requests.post(end_point_sheety,json=sheet_inputs,headers=headers_sheety)


    print(sheet_response.text)

