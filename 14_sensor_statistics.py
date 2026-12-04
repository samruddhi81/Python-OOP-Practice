import sqlite3
#Creates database if not created or connects to database if created 
con = sqlite3.connect(
    r"C:\Users\Sandeep\Desktop\ESP32-Embedded-Systems\iot_sensor_backend\sensor_data.db"
)

#Performs various operations such as count,max,min,avg
count = con.execute(
    "SELECT COUNT(*) FROM sensor_readings"
)

max_temp = con.execute(
    "SELECT MAX(temperature) FROM sensor_readings"
)

min_temp = con.execute(
    "SELECT MIN(temperature) FROM sensor_readings"
)

avg_temp = con.execute(
    "SELECT AVG(temperature) FROM sensor_readings"
)

avg_humidity = con.execute(
    "SELECT AVG(humidity) FROM sensor_readings"
)

print("Total Readings:", count.fetchone()[0])
print("Maximum Temperature:", max_temp.fetchone()[0])
print("Minimum Temperature:", min_temp.fetchone()[0])
print("Average Temperature:", avg_temp.fetchone()[0])
print("Average Humidity:", avg_humidity.fetchone()[0])

#Close the connection
con.close()