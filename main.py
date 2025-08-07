# Import the FastAPI class to create the web application
from fastapi import FastAPI

# Import the router object (which contains your /calculate endpoint)
from app.api import router

# Create an instance of the FastAPI app
# This is the main application object that handles incoming requests
app = FastAPI(title="Math Microservice")

# Include the routes defined in the separate api.py file
# This allows you to keep routes modular and organized
app.include_router(router)