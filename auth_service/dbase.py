from database import engine
from sqlalchemy import text

with engine.connect() as conn:
    conn.execute(text("DROP TABLE Order;"))
    conn.execute(text("DROP TABLE Payment;"))
    conn.commit()