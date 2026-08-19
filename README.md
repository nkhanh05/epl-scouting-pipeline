# ⚽ Premier League Analytics: Scouting & Player Profiling Pipeline

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Selenium](https://img.shields.io/badge/Selenium-Web%20Scraping-green)
![Scikit-Learn](https://img.shields.io/badge/Machine%20Learning-K--Means-orange)
![Pandas](https://img.shields.io/badge/Data-Pandas-lightgrey)

## 📌 Project Overview
This project is an end-to-end data pipeline designed to automate the scouting process for English Premier League (EPL) players (2024-2025 season). It extracts comprehensive performance data, processes it for statistical insights, and applies unsupervised machine learning to group players into distinct playstyle archetypes.

## 🚀 Key Features
*   **Automated Data Extraction:** Built a robust web scraper using **Selenium** to navigate dynamic content on FBref, extracting over 100+ nested statistical attributes (passing, shooting, defense, possession) for players with >90 minutes played.
*   **Data Processing & EDA:** Cleaned missing values and aggregated league-wide and team-specific statistics (mean, median, std) using **Pandas**.
*   **Machine Learning (Clustering):** Applied **StandardScaler** and **K-Means Clustering** to categorize players into 3 distinct archetypes based on purely statistical performance, independent of their official positions.
*   **Dimensionality Reduction:** Utilized **PCA** to reduce high-dimensional player data into a 2D space for intuitive visualization.

## 📁 Repository Structure
```text
epl-scouting-analytics/
├── data/
│   ├── raw/                 # Unprocessed scraped CSVs
│   └── processed/           # Cleaned data (results.csv, results2.csv, top_teams.txt)
├── notebooks/
│   └── eda_and_clustering.ipynb # EDA, K-means clustering, and PCA visualizations
├── src/
│   ├── __init__.py
│   ├── scraper.py           # Selenium scripts for fbref
│   ├── processor.py         # Data cleaning and statistical aggregations
│   └── clustering.py        # ML models and feature scaling
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

## ⚙️ Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/epl-scouting-analytics.git
   cd epl-scouting-analytics
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Data Pipeline:**
   *Note: The scraper requires a compatible web driver. Consider using `webdriver-manager` or ensure your driver is correctly added to your system PATH.*
   ```bash
   # 1. Scrape the latest data
   python src/scraper.py
   
   # 2. Process statistics
   python src/processor.py
   
   # 3. Run clustering algorithm
   python src/clustering.py
   ```

4. **View Visualizations:**
   Open `notebooks/eda_and_clustering.ipynb` in Jupyter to view the data distributions and PCA scatter plots.

## 🧠 Future Enhancements
*   Integrate transfer value data from `footballtransfers.com` to train a supervised predictive model for estimating player market values.
*   Automate the Selenium scraper via GitHub Actions to run weekly post-matchday.

## 👨‍💻 Author
**Nguyễn Trọng Nam Khánh**
*   Aspiring AI Engineer / Data Scientist
