# 🧸 Kids Safe Player
A simple Flask web app to browse and watch curated children's videos with category filtering.

---

✨ Features
- Explore: Pick from `all`, `education`, `stories`, or `movies` to filter videos.
- Watch: Play selected YouTube videos inside the embedded player.
- Direct Links: Open `/watch/<video_id>` while keeping the active category.
- CSV Catalog: Reads video IDs, categories (`bucket`), and titles from a CSV file.

---

📦 Modules Used
- flask (web app, routing, templates, request handling)
- csv (reading `children_media.csv`)
- os (building the CSV file path and checking if it exists)

---

📁 Folders
project_folder:
1. app.py
2. static/
   - children_media.csv
   - styles.css
3. templates/
   - main.html

---

▶️ How to Run
1. Install required packages:
2. pip install flask
3. Add your video rows (`video_id,bucket,title`) in `static/children_media.csv`.
4. Run the app:
5. python app.py
