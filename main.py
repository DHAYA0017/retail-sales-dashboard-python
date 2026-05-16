import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

CSV_FILE = "ENTER YOUR CSV FILE"
df = None


# -------------------------
# Load Data
# -------------------------
def load_data():
    global df
    try:
        df = pd.read_csv(CSV_FILE)
        print("Dataset loaded successfully!")
        print(df.head())
    except FileNotFoundError:
        print("File not found.")


# -------------------------
# Clean Data
# -------------------------
def clean_data():
    global df
    if df is None:
        print("Load dataset first.")
        return

    numerical_cols = ["Quantity Sold", "Unit Price", "Total Sales Amount"]
    categorical_cols = ["Payment Method", "Customer Segment"]

    for col in numerical_cols:
        df[col] = df[col].fillna(df[col].mean())

    for col in categorical_cols:
        df[col] = df[col].fillna(df[col].mode()[0])

    df["Date"] = pd.to_datetime(df["Date"])

    print("Data cleaned successfully!")


# -------------------------
# Payment Analysis
# -------------------------
def payment_analysis():
    print(df["Payment Method"].value_counts())


# -------------------------
# City Orders
# -------------------------
def city_orders():
    print(df["City"].value_counts().head())


# -------------------------
# Premium Low Sales Products
# -------------------------
def premium_low_sales():
    avg_price = df["Unit Price"].mean()
    avg_quantity = df["Quantity Sold"].mean()

    result = df[
        (df["Unit Price"] > avg_price) &
        (df["Quantity Sold"] < avg_quantity)
    ]

    print(result[["Product Name", "Unit Price", "Quantity Sold"]])


# -------------------------
# Top Customers
# -------------------------
def top_customers():
    result = df.groupby("Customer ID")["Total Sales Amount"].sum()
    print(result.sort_values(ascending=False).head(10))


# -------------------------
# Repeat Buyers
# -------------------------
def repeat_buyers():
    customer_orders = df["Customer ID"].value_counts()

    repeat = customer_orders[customer_orders > 1].count()
    one_time = customer_orders[customer_orders == 1].count()

    print("Repeat Buyers:", repeat)
    print("One-Time Buyers:", one_time)


# -------------------------
# Visualizations
# -------------------------
def visualize():
    daily_orders = df.groupby("Date").size()

    plt.figure(figsize=(10, 5))
    plt.plot(daily_orders)
    plt.title("Daily Order Volume")
    plt.show()

    plt.figure(figsize=(8, 5))
    sns.countplot(x="Customer Segment", data=df)
    plt.title("Orders by Customer Segment")
    plt.show()


# -------------------------
# Export Reports
# -------------------------
def export_reports():
    top_products = df.groupby("Product Name")["Total Sales Amount"].sum()
    top_products.sort_values(ascending=False).head(10).to_csv("Top_10_Products.csv")

    print("Reports exported successfully!")


# -------------------------
# Menu
# -------------------------
def menu():
    while True:
        print("\nRetail Sales Analysis Dashboard")
        print("1. Load Data")
        print("2. Clean Data")
        print("3. Payment Analysis")
        print("4. City Orders")
        print("5. Premium Low Sales")
        print("6. Top Customers")
        print("7. Repeat Buyers")
        print("8. Visualizations")
        print("9. Export Reports")
        print("10. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            load_data()
        elif choice == "2":
            clean_data()
        elif choice == "3":
            payment_analysis()
        elif choice == "4":
            city_orders()
        elif choice == "5":
            premium_low_sales()
        elif choice == "6":
            top_customers()
        elif choice == "7":
            repeat_buyers()
        elif choice == "8":
            visualize()
        elif choice == "9":
            export_reports()
        elif choice == "10":
            print("Exiting...")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    menu()
