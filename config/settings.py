import os
from dotenv import load_dotenv
load_dotenv()
DB_CONFIG={
    "host":os.getenv("DB_HOST"),
    "port":os.getenv("DB_PORT",5432),
    "user":os.getenv("DB_USER"),
    "dbname":os.getenv("DB_NAME"),
    "password":os.getenv("DB_PASSWORD"),
}
required_fields=['host','dbname','user','password']
for field in required_fields:
    if not DB_CONFIG[field]:
        raise ValueError(f"Missing database configuration: {field}")