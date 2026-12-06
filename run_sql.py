import duckdb

con = duckdb.connect()

with open("analysis.sql", "r") as f:
    sql = f.read()

for query in sql.split(";"):
    if query.strip():
        result = con.execute(query)
        if result.description:
            print(result.df())

con.close()