from sqlalchemy import create_engine

DB_USER = "root"
DB_PASSWORD = "your_mysql_password"
DB_HOST = "localhost"
DB_NAME = "jobtellect"

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
)