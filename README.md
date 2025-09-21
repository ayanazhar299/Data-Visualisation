# Data Visualization (SAT & Cricket) with matplotlib

This mini project demonstrates **bar charts** and **histograms** using `matplotlib` on two small datasets:
- **SAT scores** (students + scores)
- **Cricket stats** (players + runs/wickets/matches)

> One chart per figure, no custom colors; uses default `matplotlib` settings.

---

## 📦 Setup
```bash
# 1) Open this folder in VS Code
# 2) Create & activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate

# 3) Install dependencies
pip install -r requirements.txt
```

## ▶️ Run (Save Charts to the outputs/ folder)

### A) SAT dataset
**Histogram of SAT scores**
```bash
python scripts/plot_data.py sat hist --data data/sat_scores.csv --out outputs/sat_hist.png
```

**Bar chart of Top 10 SAT scores**
```bash
python scripts/plot_data.py sat bar --data data/sat_scores.csv --top 10 --out outputs/sat_top10_bar.png
```

### B) Cricket dataset
**Bar chart of Top 8 by Runs (change metric to Wickets/Matches if you like)**
```bash
python scripts/plot_data.py cricket bar --data data/cricket_stats.csv --metric Runs --top 8 --out outputs/cricket_top_runs_bar.png
```

**Histogram of Runs distribution (change metric to Wickets/Matches if you like)**
```bash
python scripts/plot_data.py cricket hist --data data/cricket_stats.csv --metric Runs --out outputs/cricket_runs_hist.png
```

---

## 🖼 Where are the images saved?
All charts are saved to the **`outputs/`** folder as PNG files (ready to upload as screenshots to your GitHub repo).

---

## 🧭 Project Structure
```
data-visualization/
├─ data/
│  ├─ sat_scores.csv
│  └─ cricket_stats.csv
├─ outputs/                 # generated charts (PNG)
├─ scripts/
│  └─ plot_data.py          # CLI for plotting
├─ requirements.txt
└─ README.md
```

---

## ⬆️ Upload to GitHub
1. Create a repo (e.g., `data-visualization`) on GitHub.
2. In VS Code terminal:
```bash
git init
git add .
git commit -m "Initial commit: data viz with matplotlib"
git branch -M main
git remote add origin https://github.com/<username>/data-visualization.git
git push -u origin main
```
3. Add the generated PNGs from `outputs/` and push again after you run the scripts.

---

Made for Aayan's Month 1 GitHub plan.