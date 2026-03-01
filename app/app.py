import pandas as pd
import joblib
from flask import Flask, request, render_template

model=joblib.load(r'C:\Users\Mado\Desktop\plane_sat\models\plane_satisfaction_model (1).joblib')
app=Flask(__name__)

def prepare_data(data):
    Age = data.get('Age')
    Class = data.get('Class')
    Flight_Distance = data.get('Flight Distance')
    Inflight_wifi_service = data.get('Inflight wifi service')
    Departure_Arrival_time_convenient = data.get('Departure/Arrival time convenient')
    Ease_of_Online_booking = data.get('Ease of Online booking')
    Gate_location = data.get('Gate location')
    Food_and_drink = data.get('Food and drink')
    Online_boarding = data.get('Online boarding')
    Seat_comfort = data.get('Seat comfort')
    Inflight_entertainment = data.get('Inflight entertainment')
    On_board_service = data.get('On-board service')
    Leg_room_service = data.get('Leg room service')
    Baggage_handling = data.get('Baggage handling')
    Checkin_service = data.get('Checkin service')
    Inflight_service = data.get('Inflight service')
    Cleanliness = data.get('Cleanliness')
    Departure_Delay_in_Minutes = data.get('Departure Delay in Minutes')
    Arrival_Delay_in_Minutes = data.get('Arrival Delay in Minutes')
    Type_of_Travel_Business = data.get('Type of Travel_Business travel')
    Type_of_Travel_Personal = data.get('Type of Travel_Personal Travel')
    Customer_Type_Loyal = data.get('Customer Type_Loyal Customer')
    Customer_Type_Disloyal = data.get('Customer Type_disloyal Customer')
    example_customer = pd.DataFrame({
        "Age": [int(Age)],
        "Class": [Class],
        "Flight Distance": [float(Flight_Distance)],
        "Inflight wifi service": [int(Inflight_wifi_service)],
        "Departure/Arrival time convenient": [int(Departure_Arrival_time_convenient)],
        "Ease of Online booking": [int(Ease_of_Online_booking)],
        "Gate location": [int(Gate_location)],
        "Food and drink": [int(Food_and_drink)],
        "Online boarding": [int(Online_boarding)],
        "Seat comfort": [int(Seat_comfort)],
        "Inflight entertainment": [int(Inflight_entertainment)],
        "On-board service": [int(On_board_service)],
        "Leg room service": [int(Leg_room_service)],
        "Baggage handling": [int(Baggage_handling)],
        "Checkin service": [int(Checkin_service)],
        "Inflight service": [int(Inflight_service)],
        "Cleanliness": [int(Cleanliness)],
        "Departure Delay in Minutes": [float(Departure_Delay_in_Minutes)],
        "Arrival Delay in Minutes": [float(Arrival_Delay_in_Minutes)],
        "Type of Travel": [Type_of_Travel_Business],
        "Customer Type_": [Customer_Type_Loyal],
        
    })

    return example_customer
    
   

@app.route('/', methods=['GET'])
def home():
   return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.form
    prepared_data = prepare_data(data)
    pred = model.predict(prepared_data)[0]

    if pred == 'Yes':
        result = "Passenger is Satisfied"
    else:
        result = "Passenger is Neutral or Dissatisfied"

    return render_template('index.html', prediction=result)

app.run(debug=True, host='127.0.0.1', port=5000)