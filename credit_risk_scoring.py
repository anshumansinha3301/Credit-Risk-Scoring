#!/usr/bin/env python3
import random
from typing import List, Dict

class Applicant:
    def __init__(self, name: str, income: float, debt: float, credit_history: int, age: int):
        self.name = name
        self.income = income
        self.debt = debt
        self.credit_history = credit_history  # in years
        self.age = age
        self.score = 0
        self.risk = ""

    def calculate_score(self):
        self.score = (
            0.4 * (self.income / (self.debt + 1)) +
            0.3 * self.credit_history +
            0.2 * max(0, (self.age - 21)/40) * 100 +
            0.1 * random.uniform(0,10)
        )
        if self.score > 75:
            self.risk = "Low"
        elif self.score > 50:
            self.risk = "Medium"
        else:
            self.risk = "High"

class CreditRiskSimulator:
    def __init__(self, applicants: List[Applicant]):
        self.applicants = applicants

    def run(self):
        for applicant in self.applicants:
            applicant.calculate_score()

    def summary(self) -> List[Dict[str, str]]:
        return [{"Name": a.name, "Score": round(a.score,2), "Risk": a.risk} for a in self.applicants]

def demo():
    applicants = [
        Applicant("Alice", 50000, 10000, 5, 30),
        Applicant("Bob", 30000, 15000, 2, 25),
        Applicant("Charlie", 80000, 5000, 10, 40),
        Applicant("David", 20000, 25000, 1, 22),
        Applicant("Eva", 60000, 12000, 7, 35)
    ]

    simulator = CreditRiskSimulator(applicants)
    simulator.run()
    print("Credit Risk Summary:")
    for res in simulator.summary():
        print(res)

if __name__ == "__main__":
    demo()
