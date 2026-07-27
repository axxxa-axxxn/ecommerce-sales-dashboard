import pandas as pd

def load_dataset():
    try:
        df = pd.read_csv("sales_data.csv")
        print("\nSales dataset loaded successfully!\n")
        return df
    except FileNotFoundError:
        print("Error: sales_data.csv not found.")
        return None
    except Exception as e:
        print("Error:", e)
        return None

def dataset_summary(df):

    print("\n" + "=" * 60)
    print("DATASET SUMMARY")
    print("=" * 60)

    print(f"Total Rows      : {df.shape[0]}")
    print(f"Total Columns   : {df.shape[1]}")
    print("\nColumn Names")
    print(df.columns.tolist())
    print("\nData Types")
    print(df.dtypes)
    print("\nMissing Values")
    print(df.isnull().sum())
    print("\nBasic Statistics")
    print(df.describe())
    print("\nTotal Orders")
    print(df["Order ID"].nunique())
    print("\nTotal Customers")
    print(df["Customer Name"].nunique())
    print("\nTotal Products")
    print(df["Product Name"].nunique())
    print("\nTop 5 Rows")
    print(df.head())
    print("\nBottom 5 Rows")
    print(df.tail())

def top_selling_products(df):

    print("\n" + "=" * 60)
    print("TOP SELLING PRODUCTS")
    print("=" * 60)

    top_products = (
        df.groupby("Product Name")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    print(top_products)

    print("\nTop 10 Selling Products")

    print(top_products.head(10))
    
def sales_analysis(df):

    print("\n" + "=" * 60)
    print("Sales ANALYSIS")
    print("=" * 60)

    total_sales = df["Sales"].sum()
    average_sales = df["Sales"].mean()
    highest_sales = df["Sales"].max()
    lowest_sales = df["Sales"].min()

    print(f"Total Sales   : ${total_sales:,.2f}")
    print(f"Average Sales : ${average_sales:,.2f}")
    print(f"Highest Sales : ${highest_sales:,.2f}")
    print(f"Lowest Sales  : ${lowest_sales:,.2f}")
    print("\nHighest Sales Order")
    print(df.loc[df["Sales"].idxmax()])
    print("\nLowest Sales Order")
    print(df.loc[df["Sales"].idxmin()])

def profit_analysis(df):

    print("\n" + "=" * 60)
    print("PROFIT ANALYSIS")
    print("=" * 60)

    total_profit = df["Profit"].sum()
    average_profit = df["Profit"].mean()
    highest_profit = df["Profit"].max()
    lowest_profit = df["Profit"].min()

    print(f"Total Profit   : ${total_profit:,.2f}")
    print(f"Average Profit : ${average_profit:,.2f}")
    print(f"Highest Profit : ${highest_profit:,.2f}")
    print(f"Lowest Profit  : ${lowest_profit:,.2f}")
    print("\nHighest Profit Order")
    print(df.loc[df["Profit"].idxmax()])
    print("\nLowest Profit Order")
    print(df.loc[df["Profit"].idxmin()])

def category_sales(df):

    print("\n" + "=" * 60)
    print("CATEGORY-WISE SALES")
    print("=" * 60)
    summary = (
        df.groupby("Category")
        .agg(
            Orders=("Order ID", "count"),
            Total_Quantity=("Quantity", "sum"),
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum")
        )
        .sort_values(by="Total_Sales", ascending=False)
    )
    print(summary)

def monthly_sales_trends(df):

    print("\n" + "=" * 60)
    print("MONTHLY SALES TRENDS")
    print("=" * 60)

    # Convert Order Date to datetime
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    # Create Month column
    df["Month"] = df["Order Date"].dt.strftime("%B")
    monthly_summary = (
        df.groupby("Month")
        .agg(
            Orders=("Order ID", "count"),
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum")
        )
    )
    print(monthly_summary)

def customer_analysis(df):

    print("\n" + "=" * 60)
    print("CUSTOMER ANALYSIS")
    print("=" * 60)

    print(f"Total Customers : {df['Customer Name'].nunique()}")

    customer_summary = (
        df.groupby("Customer Name")
        .agg(
            Orders=("Order ID", "count"),
            Total_Spending=("Sales", "sum"),
            Total_Profit=("Profit", "sum")
        )
        .sort_values(by="Total_Spending", ascending=False)
    )
    print("\nTop 10 Customers")
    print(customer_summary.head(10))
    print("\nHighest Spending Customer")
    print(customer_summary.head(1))

def export_sales_report(df):

    print("\nGenerating Sales Report...")
    report = (
        df.groupby("Category")
        .agg(
            Orders=("Order ID", "count"),
            Quantity=("Quantity", "sum"),
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
    )
    report.to_csv("exported_report.csv")
    print("Sales report exported successfully!")
    print("File Name : exported_report.csv")

def main():

    df = load_dataset()

    if df is None:
        return

    while True:
        print("\n" + "=" * 60)
        print("      E-COMMERCE SALES DASHBOARD")
        print("=" * 60)
        print("1. Dataset Summary")
        print("2. Top Selling Products")
        print("3. Sales Analysis")
        print("4. Profit Analysis")
        print("5. Category-wise Sales")
        print("6. Monthly Sales Trends")
        print("7. Customer Analysis")
        print("8. Export Sales Report")
        print("9. Exit")

        choice = input("\nEnter your choice: ")
        if choice == "1":
            dataset_summary(df)
        elif choice == "2":
            top_selling_products(df)
        elif choice == "3":
            sales_analysis(df)
        elif choice == "4":
            profit_analysis(df)
        elif choice == "5":
            category_sales(df)
        elif choice == "6":
            monthly_sales_trends(df)
        elif choice == "7":
            customer_analysis(df)
        elif choice == "8":
            export_sales_report(df)
        elif choice == "9":
            print("\nThank you for using E-commerce Sales Dashboard!")
            break
        else:
            print("\nInvalid choice! Please try again.")

if __name__ == "__main__":
    main()