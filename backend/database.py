from sqlalchemy import create_engine

DATABASE_URL = "mysql+pymysql://root:290515%40splVR@localhost/productivity_tracker"

engine = create_engine(DATABASE_URL)