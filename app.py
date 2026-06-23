

# BACKEND 
from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])

@app.route("/")
def home():
    return {"message": "Flask is listening!"}

# Data that we can send to our front end app
# This data is normally in a json file and setup that way
resources = [
    {"id": 1, "title": "Notes", "status": "ready"},
    {"id": 2, "title": "Plans and Tests", "status": "review"},
    {"id": 3, "title": "This is data", "status": "done"}
]

#Example of a query parameter
#@app.route("/greet/<int:id>")
#def greet():
#    firstname = request.args.get("firstname", "")
#    lastname = request.args.get("lastname", "")
#    return {"message": f"Hello, {firstname} {lastname}"}

@app.route("/api/resources")
def get_resources():
    return resources 