"""
Smart Home Water Conservation Analytics System
Author: Vaibhav Pandey

Analyzes weekly household water consumption using Python, NumPy,
Pandas and Matplotlib. This version preserves the original project
logic while improving readability and exporting outputs.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def get_non_negative_float(prompt, default=None):
    while True:
        value = input(prompt).strip()
        if value == "" and default is not None:
            return float(default)
        try:
            num = float(value)
            if num < 0:
                print("Please enter a non-negative value.")
                continue
            return num
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def main():
    print("=" * 60)
    print("SMART HOME WATER CONSUMPTION ANALYTICS SYSTEM")
    print("=" * 60)

    shower_rate = get_non_negative_float(
        "Enter shower rate (L/min) [Default = 10]: ", 10
    )
    dishes_rate = get_non_negative_float(
        "Enter dishwashing rate (L/session) [Default = 15]: ", 15
    )
    laundry_rate = get_non_negative_float(
        "Enter laundry rate (L/load) [Default = 80]: ", 80
    )
    toilet_rate = get_non_negative_float(
        "Enter toilet rate (L/flush) [Default = 6]: ", 6
    )

    days = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    print("\nEnter daily usage details:\n")

    shower, dishes, laundry, toilet = [], [], [], []

    for day in days:
        print(day)
        shower.append(get_non_negative_float("Shower minutes: "))
        dishes.append(get_non_negative_float("Dishwashing sessions: "))
        laundry.append(get_non_negative_float("Laundry loads: "))
        toilet.append(get_non_negative_float("Toilet flushes: "))
        print()

    daily_shower = np.array(shower) * shower_rate
    daily_dishes = np.array(dishes) * dishes_rate
    daily_laundry = np.array(laundry) * laundry_rate
    daily_toilet = np.array(toilet) * toilet_rate
    daily_total = daily_shower + daily_dishes + daily_laundry + daily_toilet

    df = pd.DataFrame({
        "Day": days,
        "Shower": daily_shower,
        "Dishes": daily_dishes,
        "Laundry": daily_laundry,
        "Toilet": daily_toilet,
        "Total": daily_total
    })

    os.makedirs("outputs", exist_ok=True)
    df.to_csv("outputs/weekly_water_usage.csv", index=False)

    print("\n" + "=" * 60)
    print("WEEKLY WATER USAGE")
    print("=" * 60)
    print(df)

    weekly_total = df["Total"].sum()
    average_daily = df["Total"].mean()
    highest_day = df.loc[df["Total"].idxmax()]
    lowest_day = df.loc[df["Total"].idxmin()]
    std_dev = df["Total"].std()

    print("\n" + "=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)
    print(f"Total Weekly Usage      : {weekly_total:.2f} L")
    print(f"Average Daily Usage     : {average_daily:.2f} L")
    print(f"Highest Usage Day       : {highest_day['Day']} ({highest_day['Total']:.2f} L)")
    print(f"Lowest Usage Day        : {lowest_day['Day']} ({lowest_day['Total']:.2f} L)")
    print(f"Standard Deviation      : {std_dev:.2f}")

    activity_totals = {
        "Shower": df["Shower"].sum(),
        "Dishes": df["Dishes"].sum(),
        "Laundry": df["Laundry"].sum(),
        "Toilet": df["Toilet"].sum()
    }

    print("\n" + "=" * 60)
    print("ACTIVITY CONTRIBUTION")
    print("=" * 60)

    for activity, value in activity_totals.items():
        print(f"{activity:<10}: {value:.2f} L ({(value/weekly_total)*100:.2f}%)")

    highest_activity = max(activity_totals, key=activity_totals.get)

    plt.figure(figsize=(10, 6))
    for col in ["Shower", "Dishes", "Laundry", "Toilet"]:
        plt.plot(df["Day"], df[col], marker="o", label=col)
    plt.plot(df["Day"], df["Total"], marker="x",
             linestyle="--", linewidth=2, label="Total")
    plt.title("Daily Household Water Consumption")
    plt.xlabel("Day")
    plt.ylabel("Water Usage (Litres)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("outputs/weekly_water_usage.png", dpi=300)
    plt.show()

    print("\n" + "=" * 60)
    print("PERSONALIZED WATER SAVING RECOMMENDATIONS")
    print("=" * 60)

    recommendations = {
        "Shower": [
            "Reduce shower duration.",
            "Install low-flow showerheads."
        ],
        "Laundry": [
            "Wash only full loads.",
            "Use water-efficient washing machines."
        ],
        "Dishes": [
            "Run dishwasher only when full.",
            "Avoid excessive rinsing."
        ],
        "Toilet": [
            "Consider dual-flush toilets.",
            "Check for leakages regularly."
        ]
    }

    print(f"Highest Water Consuming Activity: {highest_activity}")
    for tip in recommendations[highest_activity]:
        print("-", tip)

    if average_daily > 300:
        print("\nOverall household consumption is relatively high.")
        print("Monitoring daily usage can help reduce water wastage.")

    print("\n" + "=" * 60)
    print("ANALYTICAL INSIGHTS")
    print("=" * 60)
    print(f"Weekly Consumption        : {weekly_total:.2f} Litres")
    print(f"Average Daily Consumption : {average_daily:.2f} Litres")
    print(f"Highest Usage Day         : {highest_day['Day']}")
    print(f"Lowest Usage Day          : {lowest_day['Day']}")
    print("\nProject Completed Successfully.")


if __name__ == "__main__":
    main()
