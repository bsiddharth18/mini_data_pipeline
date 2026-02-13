import os
import matplotlib.pyplot as plt

def generate_charts(analysis):

    os.makedirs("output", exist_ok=True)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    grades = analysis["grade_distribution"]
    axes[0].bar(grades.keys(), grades.values())
    axes[0].set_title("Grade Distribution")

    ages = analysis["age_distribution"]
    axes[1].bar(ages.keys(), ages.values())
    axes[1].set_title("Age Group Distribution")

    plt.tight_layout()
    plt.savefig("output/analysis_charts.png")
    plt.close()
