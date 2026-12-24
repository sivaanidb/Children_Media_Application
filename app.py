import csv
import os
from flask import Flask, render_template, request

app = Flask(__name__)

CSV_PATH = os.path.join(app.root_path, "static", "children_media.csv")
VALID_CATEGORIES = ["all", "education", "stories", "movies"]


def get_videos_from_csv(category="all"):
    """Reads videos directly from children_media.csv and optionally filters by category."""
    videos = []
    if not os.path.exists(CSV_PATH):
        return videos

    with open(CSV_PATH, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            videos.append({
                "id": row["video_id"].strip(),
                "bucket": row["bucket"].strip(),
                "title": row["title"].strip()
            })

    category = (category or "all").lower().strip()
    if category != "all":
        videos = [v for v in videos if v["bucket"].lower() == category]

    return videos


@app.route("/")
def home():
    category = request.args.get("category", "all").lower().strip()
    if category not in VALID_CATEGORIES:
        category = "all"

    videos = get_videos_from_csv(category)
    default_id = videos[0]["id"] if videos else ""
    return render_template(
        "main.html",
        video_id=default_id,
        videos=videos,
        selected_category=category
    )


@app.route("/watch/<video_id>")
def watch(video_id):
    category = request.args.get("category", "all").lower().strip()
    if category not in VALID_CATEGORIES:
        category = "all"

    videos = get_videos_from_csv(category)
    return render_template(
        "main.html",
        video_id=video_id,
        videos=videos,
        selected_category=category
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
