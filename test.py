import lancedb

# Connect to the database
db = lancedb.connect("tmp/lancedb")

# Open the "recipes" table
table = db.open_table("recipes")

# Check number of records
num_records = len(table)  # Alternative: table.to_pandas().shape[0]
print(f"Number of records in knowledge base: {num_records}")
