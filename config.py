import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-12345'
    # Format: mysql+pymysql://user:password@localhost/db_name
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:password@localhost/campus_portal_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False