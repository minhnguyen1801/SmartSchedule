from database import engine, SessionLocal

try:
    with engine.connect() as conn:
        print("Database connected")
except Exception as e:
    print(f"Connection Failed:{e}")
