import pandas as pd
from faker import Faker
import random

# Initialize Faker
fake = Faker()

# Number of rows you want
n_rows = 1000  

# Generate fake data with sensitive columns
data = []
for _ in range(n_rows):
    record = {
        "name": fake.name(),
        "age": random.randint(18, 70),
        "gender": random.choice(["Male", "Female", "Other"]),
        "race": random.choice(["Asian", "Black", "White", "Hispanic", "Other"]),
        "email": fake.email(),
        "income": random.randint(20000, 150000),
        "city": fake.city(),
    }
    data.append(record)

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("fairness_dataset.csv", index=False)

print("✅ Dataset saved as fairness_dataset.csv")
print(df.head())
