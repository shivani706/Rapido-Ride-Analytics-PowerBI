import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Set random seed for consistent data generation
np.random.seed(42)
random.seed(42)

NUM_ROWS = 1000

# Reference options
cities = ['Bangalore', 'Hyderabad', 'Delhi', 'Mumbai', 'Chennai']
vehicles = ['Bike', 'Auto', 'Cab']
statuses = ['Completed', 'Cancelled by Customer', 'Cancelled by Driver']
cancel_reasons = ['Driver Delayed', 'Change of Mind', 'Address Issue', 'Vehicle Breakdown', 'High Demand Pricing']

data = []

# Generate dataset starting from January 1, 2026
start_date = datetime(2026, 1, 1)

for i in range(1, NUM_ROWS + 1):
    booking_id = f"RAP{1000 + i}"
    
    # Random date within 180 days
    ride_date = start_date + timedelta(days=random.randint(0, 180))
    date_str = ride_date.strftime('%Y-%m-%d')
    
    # Random time (weighted towards peak commute hours)
    hour = random.choices(
        population=list(range(24)),
        weights=[1, 1, 1, 1, 1, 2, 5, 9, 10, 8, 6, 5, 5, 5, 6, 7, 9, 10, 8, 6, 4, 3, 2, 1]
    )[0]
    minute = random.randint(0, 59)
    time_str = f"{hour:02d}:{minute:02d}:00"
    
    city = random.choice(cities)
    
    # Vehicle types (Bike is most common for Rapido)
    vehicle = random.choices(vehicles, weights=[0.55, 0.30, 0.15])[0]
    
    # Booking status (75% completed, 15% customer cancelled, 10% driver cancelled)
    status = random.choices(statuses, weights=[0.75, 0.15, 0.10])[0]
    
    if status == 'Completed':
        reason = 'N/A'
        
        # Distance logic based on vehicle type
        if vehicle == 'Bike':
            dist = round(random.uniform(1.2, 12.0), 1)
            base_rate = 12
        elif vehicle == 'Auto':
            dist = round(random.uniform(1.5, 18.0), 1)
            base_rate = 16
        else:  # Cab
            dist = round(random.uniform(3.0, 30.0), 1)
            base_rate = 22
            
        fare = round((dist * base_rate) + random.randint(15, 40), 2)
        
        # Rating distribution skewed toward higher ratings
        cust_rating = random.choices([1, 2, 3, 4, 5], weights=[0.05, 0.05, 0.10, 0.35, 0.45])[0]
        driver_rating = random.choices([1, 2, 3, 4, 5], weights=[0.02, 0.03, 0.08, 0.37, 0.50])[0]
    else:
        reason = random.choice(cancel_reasons)
        dist = round(random.uniform(1.5, 15.0), 1)
        fare = 0.0
        cust_rating = ""
        driver_rating = ""

    data.append([
        booking_id, date_str, time_str, city, vehicle,
        status, reason, dist, fare, cust_rating, driver_rating
    ])

# Column headers
columns = [
    'Booking_ID', 'Date', 'Time', 'City', 'Vehicle_Type',
    'Booking_Status', 'Cancellation_Reason', 'Ride_Distance_KM',
    'Fare_Amount', 'Customer_Rating', 'Driver_Rating'
]

# Create DataFrame and export
df = pd.DataFrame(data, columns=columns)
df.to_csv('rapido_rides.csv', index=False)

print(f"✅ Success! Created 'rapido_rides.csv' with {NUM_ROWS} rows.")