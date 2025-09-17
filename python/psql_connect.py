import psycopg2

def connect(host: str, database: str, user: str, password: str, port: int = 5432):
# Define your connection parameters
    conn = psycopg2.connect(
        host=host,
        database=database,
        user=user,
        password=password,
        port=port  # adjust if your PostgreSQL listens on a different port
    )

# Create a cursor object
    cur = conn.cursor()

# Execute a query
    cur.execute("SELECT version();")

# Fetch and print the result
    db_version = cur.fetchone()
    print("Database version:", db_version)

    return conn, cur

def close(conn, cur):

    # Clean up
    cur.close()
    conn.close()

def print_response(cur):
    column_names = [desc[0] for desc in cur.description]

    print(column_names)





