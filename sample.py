from fastapi import FastAPI, Path, HTTPException
import json
app=FastAPI()

def load_data():
    with open("patients.json","r") as f:
        data = json.load(f)
    return data

@app.get("/")
def greetings():
    return {"Message": "Patients Management System"}

@app.get("/about")
def about():
    return {"Info":"This system is use to manage all the patients information"}

@app.get("/view")
def get_all():
    data = load_data()
    return data

@app.get("/patient/{patient_id}")
def get_by_id(patient_id:str = Path(...,description="Enter the patient id",example=['p001','p002'])):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail=f'the Entered ID: {patient_id} is not found')