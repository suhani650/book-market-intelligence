import pandas as pd
import matplotlib.pyplot as plt
import os

def analyze_data():
    file_path = 'data/books_data.csv'
    
    if not os.path.exists(file_path):
        print("Data file nahi mili. Pehle scraper run karein!")
        return

    try:
        # 'on_bad_lines="skip"' error ko ignore karega
        df = pd.read_csv(file_path, on_bad_lines='skip')
        
        # Price column saaf karna
        df['Price_Numeric'] = df['Price'].str.replace('£', '').astype(float)
        
        # Analysis
        top_books = df.groupby('Title')['Price_Numeric'].mean().sort_values(ascending=False).head(5)
        
        # Plotting
        plt.figure(figsize=(10, 6))
        top_books.plot(kind='bar', color='skyblue')
        plt.title('Top 5 Most Expensive Books')
        plt.xlabel('Book Title')
        plt.ylabel('Price (£)')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        # Save
        if not os.path.exists('output'):
            os.makedirs('output')
            
        plt.savefig('output/price_analysis.png')
        print("Analysis complete! Check 'output/price_analysis.png'")
        
    except Exception as e:
        print(f"Error aaya: {e}")

if __name__ == "__main__":
    analyze_data()