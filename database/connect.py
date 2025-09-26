from psycopg2 import connect
from environs import Env

env=Env()
env.read_env()
def connect():

    return connect(
        database=env.str("DATABASE"),
        user=env.str("USER"),
        passwword=env.str("PASSWORD"),
        host=env.str("HOST"),
        port=env.str("PORT")
       
    )

def create_table():
    sql="""
    CREATE TABLE IF NOT EXISTS users(
      id BIGSERIAL PRIMARY KEY, 
      chat_id BIGINT UNIQUE, 
      name VARCHAR(100) NOT NULL, 
      phone VARCHAR(100) NOT NULL, 
      username VARCHAR(60) DEFAULT 'unknown',
      is_active BOOLEAN DEFAULT TRUE, 
      is_admin BOOLEAN DEFAULT FALSE
  );

    CREATE TABLE IF NOT EXISTS books(
      id BIGSERIAL PRIMARY KEY, 
      title VARCHAR(100) NOT NULL,
      description TEXT,
      author VARCHAR(100) NOT NULL, 
      price BIGINT NOT NULL ,
      genre VARCHAR(50) DEFAULT 'unknown', 
      quantity BIGINT NOT NULL DEFAULT 0
  );

    CREATE TABLE IF NOT EXISTS orders(
      id BIGSERIAL PRIMARY KEY, 
      book_id BIGINT REFERENCES books(id) ON DELETE CASCADE, 
      user_id BIGINT REFERENCES users(id) ON DELETE CASCADE, 
      price BIGINT NOT NULL DEFAULT 0, 
      quantity BIGINT NOT NULL DEFAULT 1, 
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, 
      status VARCHAR(60) DEFAULT 'new'
  );

"""


create_table()