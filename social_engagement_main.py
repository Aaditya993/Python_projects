

import pandas as pd
from social_post_class import SocialPost
from engagement_utils import (
    identify_peak_hours,
    summarize_content_performance,
    save_summary,
    create_heatmap
)


score_lambda = lambda likes, comments, shares: likes + (comments * 2) + (shares * 3)


def run_analysis():

    print("\nLoading CSV...")
    df = pd.read_csv("post_engagement.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    print("Tracking engagement for all posts...")
    processed = []
    for _, row in df.iterrows():
        post = SocialPost(
            post_id=row["post_id"],
            timestamp=row["timestamp"],
            likes=row["likes"],
            comments=row["comments"],
            shares=row["shares"]
        )
        processed.append(post.track_engagement(score_lambda))

    processed_df = pd.DataFrame(processed)

   
    processed_df.to_csv("post_engagement_with_scores.csv", index=False)

    
    peak = identify_peak_hours(processed_df)
    print("\nPeak engagement hours:")
    print(peak.head())

    
    summary = summarize_content_performance(processed_df)
    save_summary(summary)

    # Heatmap
    create_heatmap(processed_df)

    print("\nAnalysis Complete!")
    print("Generated:")
    print("✔ post_engagement_with_scores.csv")
    print("✔ engagement_summary.json")
    print("✔ engagement_heatmap.png")


if __name__ == "__main__":
    run_analysis()