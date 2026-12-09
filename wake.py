import psycopg2

DATABASE_URL = (
    "postgresql://neondb_owner:npg_xVSI6CyUBLJ2"
    "@ep-wild-boat-ait81mfu-pooler.c-4.us-east-1.aws.neon.tech"
    "/neondb?sslmode=require&channel_binding=require"
)

conn = psycopg2.connect(DATABASE_URL)
print("Neon compute wake request sent 🚀")
conn.close()
