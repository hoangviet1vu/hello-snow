import snowflake.connector


def get_connection(config):
  return snowflake.connector.connect(
    user=config['user'],
    password=config['password'],
    account=config['account'],
    warehouse=config['warehouse'],
    database=config['database'],
    schema=config['schema'],
  )


def hello(conn):
  cursor = conn.cursor()
  cursor.execute("SELECT CURRENT_VERSION()")
  row = cursor.fetchone()
  print(f"Hello, Snowflake! Version: {row[0]}")
  cursor.close()


if __name__ == "__main__":
  import yaml

  with open("config.yml", "r") as f:
    config = yaml.safe_load(f)

  conn = get_connection(config)
  hello(conn)
  conn.close()
