from flask import Flask, request, session, make_response, send_from_directory
from flask_cors import CORS 
from flask_migrate import Migrate
from flask_restful import Api, Resource
from dotenv import load_dotenv
from datetime import datetime
import pytz
import os
import requests
from config import db, bcrypt

# Load variables from the .env file
load_dotenv()
# Crete a FLask APp Instance
app= Flask(__name__)
# Enable cross origin resource sharing with the frontend
CORS(app, supports_credentials=True, origins=['http://localhost:5173', 'http://127.0.0.1:5173'])
# Set up either production database in the production environment or the local SQlite database for development
database_url= os.getenv("DATABASE_URL")
if database_url:
    app.config['SQLALCHEMY_DATABASE_URI']= database_url
else:
    app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///app.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']= False
app.json.compact= False
app.secret_key= os.getenv('SECRET_KEY', 'dev-secret-key')
# Only enable Secure and SameSite when in production (HTTPS)
if os.getenv('FLASK_ENV') == 'production':
    app.config['SESSION_COOKIE_SECURE'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'None'
else:
    app.config['SESSION_COOKIE_SECURE'] = False
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
# db is already initialized with metadata in extensions.py
db.init_app(app)
#For restful Apis
api = Api(app)
#Enables migrations
migrate = Migrate(app,db)
#Initialize bcrypt with app
bcrypt.init_app(app)