import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_analysis():
    # Load data
    data_path = os.path.join(os.path.dirname(__file__), '../data/cleaned_data.csv')
    if not os.path.exists(data_path):
        print(f"Data file not found at {data_path}")
        return

    df = pd.read_csv(data_path)
    print(f"Loaded {len(df)} records.")

    # Ensure graphs directory exists
    graphs_dir = os.path.join(os.path.dirname(__file__), 'graphs')
    os.makedirs(graphs_dir, exist_ok=True)

    # 1. Top Categories
    top_categories = df['Category'].value_counts().head(10)
    print("\nTop Categories:")
    print(top_categories)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_categories.values, y=top_categories.index, palette='viridis')
    plt.title('Top 10 Book Categories')
    plt.xlabel('Number of Books')
    plt.tight_layout()
    plt.savefig(os.path.join(graphs_dir, 'top_categories_bar.png'))
    plt.close()

    # 2. Average Price
    avg_price = df['Price'].mean()
    print(f"\nAverage Price: £{avg_price:.2f}")

    # Price Distribution (Histogram)
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Price'], bins=20, kde=True, color='skyblue')
    plt.title('Price Distribution')
    plt.xlabel('Price (£)')
    plt.tight_layout()
    plt.savefig(os.path.join(graphs_dir, 'price_distribution_hist.png'))
    plt.close()

    # 3. Rating Distribution
    rating_counts = df['Rating'].value_counts().sort_index()
    print("\nRating Distribution:")
    print(rating_counts)

    plt.figure(figsize=(8, 8))
    plt.pie(rating_counts, labels=rating_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
    plt.title('Rating Distribution')
    plt.tight_layout()
    plt.savefig(os.path.join(graphs_dir, 'rating_distribution_pie.png'))
    plt.close()

    # 4. Price vs Rating (Scatter Plot)
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='Price', y='Rating', hue='Availability', palette='deep')
    plt.title('Price vs Rating')
    plt.xlabel('Price (£)')
    plt.ylabel('Rating')
    plt.tight_layout()
    plt.savefig(os.path.join(graphs_dir, 'price_vs_rating_scatter.png'))
    plt.close()

    # 5. Highest & Lowest Rated Items
    highest_rated = df[df['Rating'] == df['Rating'].max()][['Title', 'Price', 'Rating']].head(5)
    lowest_rated = df[df['Rating'] == df['Rating'].min()][['Title', 'Price', 'Rating']].head(5)

    print("\nHighest Rated Items (Sample):")
    print(highest_rated)
    print("\nLowest Rated Items (Sample):")
    print(lowest_rated)

    # 6. Price-Rating Correlation
    correlation = df['Price'].corr(df['Rating'])
    print(f"\nPrice-Rating Correlation: {correlation:.2f}")

if __name__ == "__main__":
    run_analysis()
