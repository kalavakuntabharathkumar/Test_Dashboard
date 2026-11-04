import os, sqlite3
from sqlalchemy import create_engine, text
URL=os.getenv('DATABASE_URL','sqlite:///dashboard.db')
engine=create_engine(URL, connect_args={'check_same_thread':False} if URL.startswith('sqlite') else {})
def init_db():
 with engine.begin() as c:
  c.execute(text('CREATE TABLE IF NOT EXISTS results (id INTEGER PRIMARY KEY, test_id VARCHAR(255), requirement_id VARCHAR(255), outcome VARCHAR(30), duration FLOAT, run_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, message TEXT)'))
def add_result(test_id,req,outcome,duration,message=''):
 with engine.begin() as c:c.execute(text('INSERT INTO results(test_id,requirement_id,outcome,duration,message) VALUES(:t,:r,:o,:d,:m)'),{'t':test_id,'r':req,'o':outcome,'d':duration,'m':message})
def rows():
 with engine.connect() as c:return c.execute(text('SELECT test_id,requirement_id,outcome,duration,run_at,message FROM results ORDER BY id DESC')).fetchall()
