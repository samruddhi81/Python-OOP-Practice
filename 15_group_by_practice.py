import sqlite3

# Connect to the existing sensor database
con = sqlite3.connect(
    r"C:\Users\Sandeep\Desktop\ESP32-Embedded-Systems\iot_sensor_backend\sensor_data.db"
)

# Calculate average temperature for each humidity group
# Sort groups by average temperature in descending order
cursor = con.execute("""
    SELECT humidity, AVG(temperature)
    FROM sensor_readings
    GROUP BY humidity
    ORDER BY AVG(temperature) DESC
""")

# Display all grouped results
print("Average Temperature by Humidity:")
print(cursor.fetchall())

# Close the database connection
con.close()