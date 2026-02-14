import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("canteen_shop_data.csv")
# 1. head() command
print("\n1. head() - First 5 rows:") 
print(df.head())
print()

# # 2. info() command
# print("2. info() - Dataset information:") 
# df.info()
# print()

# # 3. describe() command
# print("3. describe() - Statistical summary:") 
# print(df.describe(include='all'))
# print()

# # 4. shape command
# print("4. shape - Dataset dimensions:")
# print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}") 
# print()

# print("TECHNIQUE 1: Check missing values") 
# missing = df.isnull().sum()
# print("Missing values in each column:") 
# print(missing)
# print()

# print("TECHNIQUE 2: Check duplicate rows") 
# duplicates = df.duplicated().sum() 
# print(f"Duplicate rows found: {duplicates}") 
# print()


# print("TECHNIQUE 3: Remove duplicates") 
# if duplicates > 0:
#      df.drop_duplicates(inplace=True) 
#      print(f"Removed {duplicates} duplicate rows")
# else:
#      print("No duplicates to remove")

# print(f"Rows after cleaning: {df.shape[0]}") 
# print()



# # Technique 4:Standardize column names (Renaming)
# print("\n🔹 TECHNIQUE 4: Standardize column names (Renaming)")

# print("Original columns:") 
# print(df.columns.tolist()) 
# print()
# df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_') 
# print("Cleaned columns:")
# print(df.columns.tolist()) 
# print()



# # Technique 5: Fix data types
# print("\nTECHNIQUE 5: Fix data types")

# print("Before fixing - Data types:")
# print(df.dtypes)
# print()

# # Convert Date column to datetime
# if 'Date' in df.columns:
#     df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# # Convert Time column to datetime (time format)
# if 'Time' in df.columns:
#     df['Time'] = pd.to_datetime(df['Time'], errors='coerce')

# # Fix numeric columns
# numeric_cols = ['Price', 'Quantity', 'Total', 'Customer Satisfaction']

# for col in numeric_cols:
#     if col in df.columns and df[col].dtype == 'object':
#         df[col] = pd.to_numeric(df[col], errors='coerce')

# print("After fixing - Data types:")
# print(df.dtypes)
# print()

# # Technique 5: Fix data types
# print("TECHNIQUE 5: Fix data types")

# # Show data types before fixing
# print("Before fixing - Data types:")
# print(df.dtypes)
# print()

# # Convert Date column to datetime format
# if 'Date' in df.columns:
#     df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# # Convert Time column to datetime (time format)
# if 'Time' in df.columns:
#     df['Time'] = pd.to_datetime(df['Time'], errors='coerce')

# # Convert numeric columns to proper numeric type
# numeric_cols = ['Price', 'Quantity', 'Total', 'Customer Satisfaction']

# for col in numeric_cols:
#     if col in df.columns:
#         df[col] = pd.to_numeric(df[col], errors='coerce')

# # Show data types after fixing
# print("After fixing - Data types:")
# print(df.dtypes)
# print()


# #  TECHNIQUE 6: Extract date features (Error Safe Version)

# print("\nTECHNIQUE 6: Extract date features")

# # First, standardize column names (VERY IMPORTANT)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# print("Available Columns:")
# print(df.columns)
# print()

# # Check if date column exists safely
# if 'date' in df.columns:
    
#     # Convert to datetime
#     df['date'] = pd.to_datetime(df['date'], errors='coerce')
    
#     # Extract features
#     df['year'] = df['date'].dt.year
#     df['month'] = df['date'].dt.month
#     df['day'] = df['date'].dt.day
#     df['day_of_week'] = df['date'].dt.day_name()
    
#     print(" Added columns: year, month, day, day_of_week")
#     print()
    
#     print(df[['date', 'year', 'month', 'day', 'day_of_week']].head())
#     print()

# else:
#     print(" No 'date' column found in dataset.")
#     print("Please check column names above.")





# #  TECHNIQUE 7: Extract exact transaction date
# print("\n TECHNIQUE 7: Extract exact transaction date")

# # Standardize column names (safety step)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Check if date column exists
# if 'date' in df.columns:
    
#     # Ensure datetime format
#     df['date'] = pd.to_datetime(df['date'], errors='coerce')
    
#     # Create formatted date column (YYYY-MM-DD)
#     df['exact_date'] = df['date'].dt.strftime('%Y-%m-%d')
    
#     # Print sample dates
#     print("Sample exact transaction dates:")
#     print(df['exact_date'].head(10))
    
#     print("\nDate range in dataset:")
#     print("Earliest transaction date:", df['exact_date'].min())
#     print("Latest transaction date:", df['exact_date'].max())
#     print()

# else:
#     print(" No 'date' column found in dataset.")




# #  TECHNIQUE 8: Create Meal Time Categories
# print("\n TECHNIQUE 8: Create Meal Time Categories")

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Step 1: Ensure time column exists
# if 'time' in df.columns:
    
#     # Convert to datetime format
#     df['time'] = pd.to_datetime(df['time'], errors='coerce')
    
#     # Extract hour
#     df['hour'] = df['time'].dt.hour
    
# else:
#     raise Exception(" Column 'time' not found in dataset")

# # Step 2: Create meal time categories
# def meal_time_category(hour):
#     if pd.isna(hour):
#         return 'Unknown'
#     elif hour < 11:
#         return 'Breakfast'
#     elif hour < 16:
#         return 'Lunch'
#     elif hour < 20:
#         return 'Evening Snacks'
#     else:
#         return 'Dinner'

# df['meal_time_category'] = df['hour'].apply(meal_time_category)

# print("Created categories: Breakfast, Lunch, Evening Snacks, Dinner")
# print()

# # Preview
# print(df[['time', 'hour', 'meal_time_category']].head(10))
# print()






# #  TECHNIQUE 9: Binary Encoding
# print("\n TECHNIQUE 9: Binary Encoding")

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # 1️ High Sale Indicator (based on Total amount)
# sales_threshold = df['total'].median()
# df['is_high_sale'] = df['total'].apply(lambda x: 1 if x >= sales_threshold else 0)

# # 2️ High Customer Satisfaction (>= 4 considered satisfied)
# df['is_satisfied'] = df['customer_satisfaction'].apply(
#     lambda x: 1 if x >= 4 else 0
# )

# # 3️ Online Payment Indicator
# if 'payment_method' in df.columns:
#     df['is_online_payment'] = df['payment_method'].apply(
#         lambda x: 1 if str(x).lower() in ['upi', 'card', 'online'] else 0
#     )
# else:
#     df['is_online_payment'] = 0

# print("Created binary columns:")
# print(" - is_high_sale (1 = Above median sales)")
# print(" - is_satisfied (1 = Customer rating >= 4)")
# print(" - is_online_payment (1 = Online payment method)")
# print()

# # Preview
# print(df[['total', 'customer_satisfaction', 'payment_method',
#           'is_high_sale', 'is_satisfied', 'is_online_payment']].head(10))
# print()






# # 🔹 TECHNIQUE 9: Binary Encoding
# print("\n🔹 TECHNIQUE 9: Binary Encoding")

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # 1️⃣ High Sale Indicator (based on Total amount)
# sales_threshold = df['total'].median()
# df['is_high_sale'] = df['total'].apply(lambda x: 1 if x >= sales_threshold else 0)

# # 2️⃣ High Customer Satisfaction (>= 4 considered satisfied)
# df['is_satisfied'] = df['customer_satisfaction'].apply(
#     lambda x: 1 if x >= 4 else 0
# )

# # 3️⃣ Online Payment Indicator
# if 'payment_method' in df.columns:
#     df['is_online_payment'] = df['payment_method'].apply(
#         lambda x: 1 if str(x).lower() in ['upi', 'card', 'online'] else 0
#     )
# else:
#     df['is_online_payment'] = 0

# print("Created binary columns:")
# print(" - is_high_sale (1 = Above median sales)")
# print(" - is_satisfied (1 = Customer rating >= 4)")
# print(" - is_online_payment (1 = Online payment method)")
# print()

# # Preview
# print(df[['total', 'customer_satisfaction', 'payment_method',
#           'is_high_sale', 'is_satisfied', 'is_online_payment']].head(10))
# print()





# #  TECHNIQUE 10: Create Customer Satisfaction Categories
# print("\n TECHNIQUE 10: Create Customer Satisfaction Categories")

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Define category function
# def satisfaction_category(rating):
#     if pd.isna(rating):
#         return 'Unknown'
#     elif rating <= 2:
#         return 'Low'
#     elif rating == 3:
#         return 'Medium'
#     else:
#         return 'High'

# # Apply function
# df['satisfaction_category'] = df['customer_satisfaction'].apply(satisfaction_category)

# print("Customer Satisfaction categories created: Low, Medium, High")
# print()

# # Preview
# print(df[['customer_satisfaction', 'satisfaction_category']].head(10))
# print()


# #  TECHNIQUE 11: Create Sales Category Groups
# print("\n TECHNIQUE 11: Create Sales Category Groups")

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Define sales category function
# def sales_category(total):
#     if pd.isna(total):
#         return "Unknown"
#     elif total >= 300:
#         return "Premium Sales"
#     elif total >= 200:
#         return "High Sales"
#     elif total >= 100:
#         return "Average Sales"
#     else:
#         return "Low Sales"

# # Apply function
# df['sales_category_group'] = df['total'].apply(sales_category)

# print("Sales category groups created:")
# print(" - Premium Sales")
# print(" - High Sales")
# print(" - Average Sales")
# print(" - Low Sales")
# print()

# # Preview
# print(df[['total', 'sales_category_group']].head(10))
# print()



# #  TECHNIQUE 12: Create Peak Sales Indicator
# print("\n TECHNIQUE 12: Create Peak Sales Indicator")

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Calculate 75th percentile threshold
# sales_threshold = df['total'].quantile(0.75)

# # Create binary column
# df['is_peak_sale'] = df['total'].apply(
#     lambda x: 1 if x >= sales_threshold else 0
# )

# print("Peak sales threshold:", sales_threshold)
# print("Created binary column: is_peak_sale")
# print("1 = High demand transaction, 0 = Normal transaction")
# print()

# # Preview
# print(df[['total', 'is_peak_sale']].head(10))
# print()



# #  TECHNIQUE 13: Create Yearly Sales Aggregation
# print("\n TECHNIQUE 13: Create Yearly Sales Aggregation")

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Ensure date column exists and create year column if not present
# if 'year' not in df.columns:
#     if 'date' in df.columns:
#         df['date'] = pd.to_datetime(df['date'], errors='coerce')
#         df['year'] = df['date'].dt.year
#         print("✔ 'year' column created from date")
#     else:
#         raise Exception("❌ 'date' column not found in dataset")

# # Create yearly aggregated statistics
# yearly_stats = df.groupby('year').agg(
#     total_transactions=('item', 'count'),
#     total_quantity_sold=('quantity', 'sum'),
#     total_revenue=('total', 'sum'),
#     avg_satisfaction=('customer_satisfaction', 'mean')
# ).reset_index()

# print("Yearly aggregated statistics created")
# print()

# # Merge back to main dataset
# df = df.merge(yearly_stats, on='year', how='left')

# print("Added yearly aggregated columns to main dataset")
# print()

# # Preview
# print(df[['date', 'year', 'total_transactions',
#           'total_quantity_sold', 'total_revenue',
#           'avg_satisfaction']].head(10))
# print()




# #  TECHNIQUE 14: Sales Distribution (Histogram)
# print("\n TECHNIQUE 14: Sales Distribution (Histogram)")

# import matplotlib.pyplot as plt

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# plt.figure(figsize=(10, 5))
# plt.hist(df['total'], bins=20, edgecolor='black')

# plt.title('Distribution of Total Sales Amount')
# plt.xlabel('Total Sales Amount')
# plt.ylabel('Number of Transactions')

# plt.grid(True, alpha=0.3)
# plt.show()

# print()


# #  TECHNIQUE 15: Top 10 Best-Selling Items
# print("\n TECHNIQUE 15: Top 10 Best-Selling Items")

# import matplotlib.pyplot as plt

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Group by item and calculate total quantity sold
# top_items = df.groupby('item')['quantity'].sum().sort_values(ascending=False).head(10)

# # Plot bar chart
# plt.figure(figsize=(14, 6))
# plt.bar(top_items.index, top_items.values, edgecolor='black')

# plt.title('Top 10 Best-Selling Items', fontsize=16, fontweight='bold')
# plt.xlabel('Item Name', fontsize=12)
# plt.ylabel('Total Quantity Sold', fontsize=12)

# plt.xticks(rotation=45, ha='right')
# plt.grid(axis='y', alpha=0.3)
# plt.tight_layout()
# plt.show()

# print("Top 10 best-selling items bar chart generated")
# print()




# #  TECHNIQUE 16: Transactions Per Year (Line Chart)
# print("\n TECHNIQUE 16: Transactions Per Year (Line Chart)")

# import matplotlib.pyplot as plt

# # Standardize column names (safety)
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Ensure year column exists
# if 'year' not in df.columns:
#     if 'date' in df.columns:
#         df['date'] = pd.to_datetime(df['date'], errors='coerce')
#         df['year'] = df['date'].dt.year
#     else:
#         raise Exception(" 'date' column not found in dataset")

# # Count transactions per year
# yearly_transactions = df.groupby('year')['item'].count()

# # Plot line chart
# plt.figure(figsize=(12, 5))
# yearly_transactions.plot(kind='line', marker='o')

# plt.title('Yearly Transaction Trend - College Canteen', fontsize=14, fontweight='bold')
# plt.xlabel('Year')
# plt.ylabel('Number of Transactions')

# plt.grid(True, alpha=0.3)
# plt.tight_layout()
# plt.show()

# print("Yearly transaction trend plotted successfully")
# print()




# # 🔹 TECHNIQUE 16: Daily Revenue Trend (Better for Your Dataset)
# print("\n🔹 TECHNIQUE 16: Daily Revenue Trend")

# import matplotlib.pyplot as plt

# # Clean column names
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Convert date
# df['date'] = pd.to_datetime(df['date'], errors='coerce')

# # Group by date
# daily_revenue = df.groupby('date')['total'].sum()

# # Plot
# plt.figure(figsize=(12, 6))
# plt.plot(daily_revenue.index, daily_revenue.values, marker='o', linewidth=2)

# plt.title('Daily Revenue Trend (College Canteen)', fontsize=16, fontweight='bold')
# plt.xlabel('Date')
# plt.ylabel('Total Revenue')

# plt.grid(True, alpha=0.3)
# plt.tight_layout()
# plt.show()

# print("Daily revenue trend plotted successfully")




# #  TECHNIQUE 18: Item Name Length Analysis
# print("\n TECHNIQUE 18: Item Name Length Analysis")


# # Standardize column names
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Create item name length column
# df['item_length'] = df['item'].astype(str).str.len()

# # Plot histogram
# plt.figure(figsize=(10, 5))
# plt.hist(df['item_length'], bins=20, alpha=0.7, edgecolor='black')
# plt.title('Item Name Length Distribution', fontsize=14, fontweight='bold')
# plt.xlabel('Item Name Length (characters)')
# plt.ylabel('Frequency')
# plt.grid(True, alpha=0.3)
# plt.show()

# print("Item length feature created successfully ")
# print()



# #  TECHNIQUE 19: Most Common Words in Item Names
# print("\n TECHNIQUE 19: Most Common Words in Item Names")

# from collections import Counter  


# # Standardize column names
# df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# # Combine all item names into one string
# all_words = ' '.join(df['item'].astype(str).str.lower()).split()

# # Count occurrences of each word
# word_counts = Counter(all_words)

# # Get top 15 most common words
# top_words = word_counts.most_common(15)

# print("\nTop 15 most common words in item names:")
# for word, count in top_words:
#     print(f"  {word:15s} : {count} times")

# print()


#  TECHNIQUE 20: One-Hot Encoding of Payment Method
print("\n TECHNIQUE 20: One-Hot Encoding of Payment Method")


# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Select column to one-hot encode
category_col = None
for col in df.columns:
    if 'payment_method' in col:
        category_col = col
        break

# Apply one-hot encoding if column exists
if category_col:
    dummies = df[category_col].astype(str).str.get_dummies(sep=',')
    df = pd.concat([df, dummies], axis=1)
    
    print(f"Created {dummies.shape[1]} dummy variables for '{category_col}'")
    print("Dummy columns:", list(dummies.columns))
else:
    print("No 'payment_method' column found in dataset")

print()
