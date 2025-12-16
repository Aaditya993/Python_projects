

import pandas as pd
from functools import wraps


def validate_metrics(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        for attr in ("likes", "comments", "shares"):
            val = getattr(self, attr, None)
            if val is None:
                raise ValueError(f"Missing metric: {attr}")
            if not isinstance(val, int) or val < 0:
                raise ValueError(f"{attr} must be a non-negative integer.")
        return func(self, *args, **kwargs)
    return wrapper



class SocialPost:
    def __init__(self, post_id, timestamp, likes, comments, shares):
        self.post_id = post_id
        self.timestamp = pd.to_datetime(timestamp)
        self.likes = int(likes)
        self.comments = int(comments)
        self.shares = int(shares)

    @validate_metrics
    def track_engagement(self, score_lambda):
        score = score_lambda(self.likes, self.comments, self.shares)
        return {
            "post_id": self.post_id,
            "timestamp": self.timestamp,
            "likes": self.likes,
            "comments": self.comments,
            "shares": self.shares,
            "engagement_score": score
        }

    def save_post_data(self, path):
        import csv, os
        write_header = not os.path.exists(path)
        with open(path, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if write_header:
                writer.writerow(["post_id","timestamp","likes","comments","shares"])
            writer.writerow([
                self.post_id,
                self.timestamp.isoformat(),
                self.likes,
                self.comments,
                self.shares
            ])