import os
from dotenv import load_dotenv
import ultralytics, fastapi, redis
from sqlalchemy import create_engine, text

load_dotenv()
print("imports OK")

engine = create_engine(
    os.environ["DATABASE_URL"],
    connect_args={"ssl": {"ca": "/etc/ssl/certs/ca-certificates.crt"}},
)
with engine.connect() as c:
    print("MySQL:", c.execute(text("select version()")).scalar())

r = redis.from_url(os.environ["REDIS_URL"])
r.set("mnemo:test", "hello")
print("Redis:", r.get("mnemo:test"))
