# 📊 Data Visualization with Matplotlib

A beginner-friendly project demonstrating **bar charts** and **histograms** using Python, `matplotlib`, and `pandas`.  
Datasets include **SAT scores** (with Aayan’s score 😎) and **Cricket stats** (runs, wickets, matches).  

---

## ✨ Features
- 📘 **SAT Dataset**
  - Histogram of all scores
  - Bar chart of **Top N students**
- 🏏 **Cricket Dataset**
  - Bar chart of **Top players** (by Runs, Wickets, or Matches)
  - Histogram of distribution (Runs/Wickets/Matches)
- 🖼 Charts saved automatically as PNG files in `outputs/`

---

## 📦 Setup

```bash
# Clone the repository
git clone https://github.com/<username>/data-visualization.git
cd data-visualization

# Create and activate virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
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

Made with ❤️ by Aayan as part of his GitHub Growth Plan (Month 1) 🚀
