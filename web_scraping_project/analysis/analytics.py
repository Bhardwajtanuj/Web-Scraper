import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def analyze_data():
    # Load data
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'cleaned_data.csv')
    if not os.path.exists(data_path):
        print(f"Data file not found at {data_path}")
        return

    df = pd.read_csv(data_path)
    print("Data loaded successfully.")
    print(df.head())
    print(df.info())

    # Create graphs directory
    graphs_dir = os.path.join(os.path.dirname(__file__), 'graphs')
    os.makedirs(graphs_dir, exist_ok=True)

    # Set style
    sns.set(style="whitegrid")

    # 1. Top Categories (Bar Chart)
    plt.figure(figsize=(12, 6))
    top_categories = df['Category'].value_counts().head(10)
    sns.barplot(x=top_categories.values, y=top_categories.index, palette="viridis")
    plt.title('Top 10 Book Categories')
    plt.xlabel('Number of Books')
    plt.ylabel('Category')
    plt.tight_layout()
    plt.savefig(os.path.join(graphs_dir, 'top_categories_bar.png'))
    plt.close()
    print("Generated top_categories_bar.png")

    # 2. Price Distribution (Histogram)
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Price'], bins=20, kde=True, color='blue')
    plt.title('Price Distribution of Books')
    plt.xlabel('Price (£)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig(os.path.join(graphs_dir, 'price_distribution_hist.png'))
    plt.close()
    print("Generated price_distribution_hist.png")

    # 3. Rating Distribution (Pie Chart)
    plt.figure(figsize=(8, 8))
    rating_counts = df['Rating'].value_counts().sort_index()
    plt.pie(rating_counts, labels=rating_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
    plt.title('Distribution of Book Ratings')
    plt.savefig(os.path.join(graphs_dir, 'rating_distribution_pie.png'))
    plt.close()
    print("Generated rating_distribution_pie.png")

    # 4. Price vs Rating (Scatter Plot)
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='Price', y='Rating', hue='Category', alpha=0.7, legend=False)
    plt.title('Price vs Rating')
    plt.xlabel('Price (£)')
    plt.ylabel('Rating')
    plt.tight_layout()
    plt.savefig(os.path.join(graphs_dir, 'price_vs_rating_scatter.png'))
    plt.close()
    print("Generated price_vs_rating_scatter.png")

    # Analytics Summary
    print("\n--- Analytics Summary ---")
    print(f"Total Books: {len(df)}")
    print(f"Average Price: £{df['Price'].mean():.2f}")
    print(f"Most Common Category: {df['Category'].mode()[0]}")
    print(f"Highest Rated Book: {df.loc[df['Rating'].idxmax()]['Title']} ({df['Rating'].max()})")
    print(f"Lowest Rated Book: {df.loc[df['Rating'].idxmin()]['Title']} ({df['Rating'].min()})")
    
    # Correlation
    correlation = df['Price'].corr(df['Rating'])
    print(f"Price-Rating Correlation: {correlation:.2f}")

if __name__ == "__main__":
    analyze_data()
