# Web Scraping Data Analytics Project Report

## 1. Introduction
This project aims to build a robust web scraping and data analytics system to collect and analyze book data from `books.toscrape.com`. The goal is to extract key product details, clean the data, and perform exploratory data analysis to understand pricing trends, rating distributions, and category popularity.

## 2. Architecture
The system follows a modular architecture:

```
+----------------+      +----------------+      +----------------+
|   Scraper      | ---> |   Data Store   | ---> |   Analytics    |
| (scraper.py)   |      | (CSV/JSON)     |      | (eda.ipynb)    |
+----------------+      +----------------+      +----------------+
       |                        ^                       |
       v                        |                       v
+----------------+      +----------------+      +----------------+
|   Parser       |      |   Cleaning     |      | Visualization  |
| (parser.py)    |      | (scraper.py)   |      | (graphs/)      |
+----------------+      +----------------+      +----------------+
```

## 3. Workflow
1.  **Scraping**: The `scraper.py` script iterates through pages of the website.
2.  **Parsing**: `parser.py` extracts data from the HTML using `BeautifulSoup`. It handles both the listing page (Title, Price, Rating) and the detail page (Description, UPC, Category).
3.  **Cleaning**: Data is cleaned immediately after extraction (whitespace removal, price conversion, rating normalization).
4.  **Storage**: Cleaned data is aggregated and saved to `cleaned_data.csv` and `cleaned_data.json`.
5.  **Analysis**: The `run_analysis.py` script loads the CSV, calculates statistics, and generates plots.

## 4. Data Model
The dataset consists of the following fields:
-   **Title**: String (Book title)
-   **Price**: Float (Price in GBP)
-   **Rating**: Integer (1-5 scale)
-   **Availability**: String (e.g., "In stock")
-   **Category**: String (Book genre)
-   **UPC**: String (Unique Product Code)
-   **Description**: String (Book summary)
-   **Product Link**: String (URL suffix)

## 5. Cleaning Methods
-   **Price**: Removed "£" symbol and converted to float.
-   **Rating**: Mapped text ratings ("One", "Two", etc.) to integers (1, 2, etc.).
-   **Whitespace**: Stripped leading/trailing whitespace from all text fields.
-   **Duplicates**: Removed duplicate rows based on all columns.
-   **Missing Values**: Handled gracefully; missing numeric values set to None/NaN.

## 6. Analytics & Findings
Based on the analysis of 60 scraped records:

### Top Categories
The most common categories found were:
1.  **Poetry** (7 books)
2.  **Default** (7 books)
3.  **Nonfiction** (6 books)

### Price Analysis
-   **Average Price**: £35.00
-   The price distribution shows a spread across the range, with no single dominant price point.

### Rating Distribution
-   **1 Star**: 15 books
-   **5 Stars**: 14 books
-   Ratings are fairly distributed, with a slight polarization towards 1 and 5 stars in this sample.

### Price-Rating Correlation
-   **Correlation Coefficient**: -0.03
-   There is **no significant correlation** between price and rating. Higher-priced books do not necessarily have higher ratings.

## 7. Conclusion
The project successfully implemented a full scraping pipeline. The data collection was robust, handling pagination and detail page extraction. The analysis revealed that for this sample, book prices vary significantly and are not indicative of the book's rating. The modular design allows for easy extension to scrape more pages or additional fields.
