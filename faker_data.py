import pandas as pd
import random
from faker import Faker

fake = Faker()
Faker.seed(42)
random.seed(42)

def generate_data(n=200):
    data = []
    genders = ["Male", "Female", "Other"]
    races = ["Asian", "Black", "White", "Hispanic", "Other"]

    for i in range(n):
        name = fake.name()
        gender = random.choice(genders)
        race = random.choice(races)
        age = random.randint(18, 70)
        email = fake.email()
        income = round(random.uniform(20000, 150000), 2)
        credit_score = random.randint(300, 850)

        # simple rule for target: approve if credit score > 650 and income > 40k
        loan_approved = 1 if credit_score > 650 and income > 40000 else 0

        data.append([i+1, name, gender, race, age, email, income, credit_score, loan_approved])

    df = pd.DataFrame(data, columns=[
        "id", "name", "gender", "race", "age", "email", 
        "income", "credit_score", "loan_approved"
    ])
    return df

if __name__ == "__main__":
    df = generate_data(200)
    df.to_csv("data/dataset.csv", index=False)
    print("✅ Faker dataset generated at data/dataset.csv")
    print(df.head())
