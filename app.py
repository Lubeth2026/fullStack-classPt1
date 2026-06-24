

# BACKEND 
from flask import Flask, request
from flask_cors import CORS
from helpers import get_next_id
import json

app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])

@app.route("/")
def home():
    return {"message": "Flask is listening!"}

# If you want to expose API helps with project building
@app.get("/health")
def health():
    return {"healthy": True}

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

@app.route("/api/resources")
def create_resource():
    resource = request.get_json()
    if not resource:
        return {"error": "Request body must be JSON."}, 400
    
    if "title" not in resource:
        return {"error": "Title is a required field."}, 400
    
    new_resource = {"id": get_next_id(resources), "title": resource["title"], "status": resource["status"]}
    resources.append(new_resource)
    # with open("myResources.json", "w") as file:
    # json.dump(resources, file)
    return {"message": "Item added to resources", "item_added": resource}, 201