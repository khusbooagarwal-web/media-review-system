import psycopg
from psycopg.rows import dict_row
from config.settings import DB_CONFIG
def get_connection():
    connection=psycopg.connect(
        **DB_CONFIG,
        row_factory=dict_row
    )
    return connection
