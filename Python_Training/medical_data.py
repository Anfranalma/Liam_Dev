import pymysql
import pprint
from tabulate import tabulate
import csv

#Establish MySQL Connection
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="medical"
)

cursor = connection.cursor()

### TESTING 

# # Execute SQL Query
# cursor.execute("SELECT * FROM information_schema.processlist;")

# # Fetch all results
# rows = cursor.fetchall()

# # Fetch column names
# columns = [desc[0] for desc in cursor.description]

# # Print results as a formatted table
# print(tabulate(rows, headers=columns, tablefmt="psql"))

# # Close the Connection

### END TESTING

###WORKING

# with open('C:\\Users\\Manfariel\\Documents\\DevelopmetNProgramming\\Development_NewBorn\\ProjectsNDevelopment\\Development\\Projects_2025\\Python_Training\\insurance.csv', mode='r') as data:
#     csvData = csv.reader(data)
#     next(csvData)
    
#     for row in csvData:
#         try:
#             # Convert float values
#             row[2] = float(row[2])  # Convert BMI to float
#             row[6] = float(row[6])  # Convert charges to float
            
#             sql = """INSERT INTO medical.insurance(age, sex, bmi, children, smoker, region, charges) 
#                      VALUES(%s, %s, %s, %s, %s, %s, %s);"""
#             cursor.execute(sql, row)
#         except Exception as e:
#             print(f"Error inserting row {row}: {e}")
        
# connection.commit()
# cursor.close()
# connection.close()
# print("Connection closed successfully!")

###INSERTING PROCESS COMPLETED

cursor.execute("SELECT * FROM information_schema.processlist;")

# Fetch all results
rows = cursor.fetchall()

# Fetch column names
columns = [desc[0] for desc in cursor.description]

# Print results as a formatted table
print(tabulate(rows, headers=columns, tablefmt="psql"))

# Close the Connection


