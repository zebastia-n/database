from sqlalchemy import create_engine, text

engine = create_engine(
    "mssql+pyodbc://@localhost/BookStore?"
    "driver=ODBC+Driver+18+for+SQL+Server&"
    "trusted_connection=yes&"
    "TrustServerCertificate=yes"
)

query = text("SELECT * FROM dbo.Employees")



with engine.connect() as conn:
    result = conn.execute(query)
    for row in result:
        print(row)