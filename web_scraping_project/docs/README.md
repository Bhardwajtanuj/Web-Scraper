# Web Scraping Data Analytics Project

## Project Overview
This project implements a complete web scraping and data analytics pipeline. It scrapes book data from [Books to Scrape](http://books.toscrape.com), cleans and processes the data, performs exploratory data analysis (EDA), and generates visualizations to uncover insights about book prices, ratings, and categories.

## Features
- **Scraper**: Fetches book details including Title, Price, Rating, Availability, UPC, and Category.
- **Data Cleaning**: Handles whitespace, converts prices to float, normalizes ratings, and removes duplicates.
- **Analytics**: Calculates top categories, average prices, rating distributions, and correlations.
- **Visualization**: Generates bar charts, histograms, pie charts, and scatter plots.

## Folder Structure
```
/web_scraping_project
    /scraper
        scraper.py      # Main scraping script
        parser.py       # HTML parsing logic
    /data
        raw_data.html   # Sample raw HTML
        cleaned_data.csv # Processed data (CSV)
        cleaned_data.json # Processed data (JSON)
    /analysis
        eda.ipynb       # Jupyter Notebook for EDA
        run_analysis.py # Python script to run analysis and generate graphs
        graphs/         # Generated plots
    /docs
        README.md       # This file
        project_report.md # Detailed project report
```

## Setup & Usage

### Prerequisites
- Python 3.x
- Libraries: `requests`, `beautifulsoup4`, `pandas`, `matplotlib`, `seaborn`

### Installation
1. Clone the repository or download the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Project
1. **Run the Scraper**:
   ```bash
   python scraper/scraper.py
   ```
   This will scrape data and save it to `data/cleaned_data.csv` and `data/cleaned_data.json`.

2. **Run Analysis**:
   ```bash
   python analysis/run_analysis.py
   ```
   This will generate graphs in `analysis/graphs/` and print insights to the console.

3. **View Notebook**:
   Open `analysis/eda.ipynb` in Jupyter Notebook or VS Code to explore the analysis interactively.

## Dataset Explanation
The dataset contains information about books scraped from `books.toscrape.com`.
- **Title**: Name of the book.
- **Price**: Price in £ (GBP).
- **Rating**: Rating out of 5 (integer).
- **Availability**: Stock status.
- **Category**: Genre of the book.
- **UPC**: Universal Product Code.
- **Description**: Brief description of the book.

## Graphs Preview
Generated graphs can be found in the `analysis/graphs/` folder:
- `top_categories_bar.png`: Most popular book categories.
- `price_distribution_hist.png`: Distribution of book prices.
- `rating_distribution_pie.png`: Proportion of books by rating.
- `price_vs_rating_scatter.png`: Relationship between price and rating.
