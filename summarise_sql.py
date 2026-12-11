import duckdb

con = duckdb.connect()            # an in-memory database: nothing saved to disk
con.sql("CREATE OR REPLACE VIEW carbon AS SELECT * FROM 'output/*.csv'")

#con.sql("SELECT COUNT(*) AS total_rows FROM 'output/*.csv'").show()
#con.sql("""SELECT "index", COUNT(*) FROM 'output/*.csv' GROUP BY "INDEX" """).show()
#con.sql("""SELECT ROUND(AVG(forecast), 1) FROM'output/*.csv' """).show()
#con.sql("""SELECT MAX(forecast) FROM 'output/*.csv'  """).show()

con.sql("""
    SELECT COUNT(*)                               AS total_rows,
           ROUND(AVG(forecast), 1)                AS avg_forecast,
           MAX(forecast)                          AS max_forecast,
           arg_max("from", forecast)              AS highest_time, 
           COUNT(*) FILTER (WHERE actual IS NULL) AS missing_actual                   
           FROM carbon
""").show()

con.sql("""
    SELECT "index", COUNT(*) AS row_count
    FROM carbon
    GROUP BY "index"
    ORDER BY row_count DESC
""").show()