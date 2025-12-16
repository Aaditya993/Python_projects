

import pandas as pd
import json
import seaborn as sns
import matplotlib.pyplot as plt


def identify_peak_hours(df):
    df["hour"] = df["timestamp"].dt.hour
    peak = df.groupby("hour")["engagement_score"].sum().sort_values(ascending=False)
    return peak


def summarize_content_performance(df):
    summary = df.groupby("post_id")["engagement_score"].sum().sort_values(ascending=False)
    return summary.to_dict()


def save_summary(summary_dict, path="engagement_summary.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(summary_dict, f, indent=4)


def create_heatmap(df):
    df["day"] = df["timestamp"].dt.date
    df["hour"] = df["timestamp"].dt.hour

    pivot = df.pivot_table(
        index="day",
        columns="hour",
        values="engagement_score",
        aggfunc="sum"
    )

    plt.figure(figsize=(12, 6))
    sns.heatmap(pivot, annot=False)
    plt.title("Engagement Heatmap (Day vs Hour)")
    plt.savefig("engagement_heatmap.png")
    plt.close()