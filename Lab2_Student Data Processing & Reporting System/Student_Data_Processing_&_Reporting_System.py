import pandas as pd
import numpy as np


def load_student_data():
    data = pd.read_csv("students.csv")
    print("\nStudent data loaded successfully.")
    return data


def clean_student_data(data):
    data = data.copy()

    print("\nSTUDENT DATA CLEANING")
    print("Rows before cleaning:", len(data))

    data = data.drop_duplicates()

    number_columns = ["maths", "science", "english", "attendance_pct"]

    for column in number_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    for column in number_columns:
        data.loc[(data[column] < 0) | (data[column] > 100), column] = np.nan

    for column in number_columns:
        average = data[column].mean()
        data[column] = data[column].fillna(average)

    text_columns = ["name", "department", "gender", "city"]

    for column in text_columns:
        data[column] = data[column].fillna("Unknown")

    print("Rows after cleaning:", len(data))
    print("Missing values remaining:", int(data.isnull().sum().sum()))

    return data


def student_analysis(data):
    data = data.copy()

    subjects = ["maths", "science", "english"]

    data["total"] = data[subjects].sum(axis=1)
    data["percentage"] = (data["total"] / 3).round(2)

    data["result"] = np.where(
        (data["maths"] >= 35) &
        (data["science"] >= 35) &
        (data["english"] >= 35),
        "Pass",
        "Fail"
    )

    return data


def student_numpy_report(data):
    marks = data[["maths", "science", "english"]].to_numpy()

    print("\nNUMPY MARKS STATISTICS")
    print("Average marks:", round(np.mean(marks), 2))
    print("Highest marks:", np.max(marks))
    print("Lowest marks:", np.min(marks))
    print("Median marks:", np.median(marks))


def student_filter(data):
    print("\nSTUDENTS SCORING ABOVE 80%")
    result = data[data["percentage"] > 80]

    if result.empty:
        print("No students found.")
    else:
        print(result[["name", "department", "percentage"]].to_string(index=False))


def student_sort(data):
    print("\nSTUDENT RANKING")
    result = data.sort_values("percentage", ascending=False)
    print(result[["name", "department", "percentage", "result"]].to_string(index=False))


def student_department_report(data):
    print("\nDEPARTMENT-WISE AVERAGE")
    result = data.groupby("department")["percentage"].mean().round(2)
    print(result.to_string())


def create_student_report(data):
    total_students = len(data)
    average = round(data["percentage"].mean(), 2)
    highest = round(data["percentage"].max(), 2)
    lowest = round(data["percentage"].min(), 2)
    passed = int((data["result"] == "Pass").sum())
    failed = int((data["result"] == "Fail").sum())

    report = (
        "STUDENT PERFORMANCE REPORT\n"
        "--------------------------\n"
        f"Total students: {total_students}\n"
        f"Class average: {average}%\n"
        f"Highest percentage: {highest}%\n"
        f"Lowest percentage: {lowest}%\n"
        f"Students passed: {passed}\n"
        f"Students failed: {failed}\n"
    )

    print("\n" + report)

    with open("output/student_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    data.to_csv("output/cleaned_students.csv", index=False)
    print("Student report saved in the output folder.")


def load_sales_data():
    data = pd.read_csv("sales.csv")
    print("\nSales data loaded successfully.")
    return data


def clean_sales_data(data):
    """Remove duplicate orders and fill missing values."""
    data = data.copy()

    print("\nSALES DATA CLEANING")
    print("Rows before cleaning:", len(data))

    data = data.drop_duplicates()

    data["quantity"] = pd.to_numeric(data["quantity"], errors="coerce")
    data["unit_price"] = pd.to_numeric(data["unit_price"], errors="coerce")

    data.loc[data["quantity"] < 0, "quantity"] = np.nan
    data.loc[data["unit_price"] < 0, "unit_price"] = np.nan

    data["quantity"] = data["quantity"].fillna(data["quantity"].mean())
    data["unit_price"] = data["unit_price"].fillna(data["unit_price"].mean())


    text_columns = ["product", "category", "region", "order_date"]

    for column in text_columns:
        data[column] = data[column].fillna("Unknown")

    print("Rows after cleaning:", len(data))
    print("Missing values remaining:", int(data.isnull().sum().sum()))

    return data


def sales_analysis(data):
    data = data.copy()

    data["revenue"] = data["quantity"] * data["unit_price"]
    data["revenue"] = data["revenue"].round(2)

    return data


def sales_region_report(data):
    print("\nREVENUE BY REGION")
    result = data.groupby("region")["revenue"].sum().round(2)
    print(result.to_string())


def sales_category_report(data):
    """Calculate total revenue in each product category."""
    print("\nREVENUE BY CATEGORY")
    result = data.groupby("category")["revenue"].sum().round(2)
    print(result.to_string())


def sales_product_report(data):
    print("\nPRODUCT SALES SUMMARY")
    result = data.groupby("product")["revenue"].sum().sort_values(ascending=False)
    print(result.to_string())

    print("\nBest-selling product:", result.index[0])
    print("Highest product revenue:", round(result.iloc[0], 2))


def create_sales_report(data):
    total_orders = len(data)
    total_revenue = round(data["revenue"].sum(), 2)
    average_order_value = round(data["revenue"].mean(), 2)

    region_sales = data.groupby("region")["revenue"].sum()
    category_sales = data.groupby("category")["revenue"].sum()
    product_sales = data.groupby("product")["revenue"].sum()

    best_region = region_sales.idxmax()
    best_category = category_sales.idxmax()
    best_product = product_sales.idxmax()

    report = (
        "BUSINESS SALES REPORT\n"
        "---------------------\n"
        f"Total orders: {total_orders}\n"
        f"Total revenue: {total_revenue}\n"
        f"Average order value: {average_order_value}\n"
        f"Best region: {best_region}\n"
        f"Best category: {best_category}\n"
        f"Best-selling product: {best_product}\n"
    )

    print("\n" + report)

    with open("output/sales_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    data.to_csv("output/cleaned_sales.csv", index=False)
    print("Sales report saved in the output folder.")

def main():
    print("==========================================")
    print(" STUDENT AND BUSINESS DATA REPORTING SYSTEM")
    print("==========================================")

    students = load_student_data()
    students = clean_student_data(students)
    students = student_analysis(students)

    sales = load_sales_data()
    sales = clean_sales_data(sales)
    sales = sales_analysis(sales)

    while True:
        print("\nMAIN MENU")
        print("1. Student data options")
        print("2. Business sales options")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nSTUDENT MENU")
            print("1. Show student records")
            print("2. NumPy statistics")
            print("3. Filter students above 80%")
            print("4. Sort students by percentage")
            print("5. Department-wise report")
            print("6. Generate student report")

            student_choice = input("Enter your choice: ")

            if student_choice == "1":
                print(students.to_string(index=False))
            elif student_choice == "2":
                student_numpy_report(students)
            elif student_choice == "3":
                student_filter(students)
            elif student_choice == "4":
                student_sort(students)
            elif student_choice == "5":
                student_department_report(students)
            elif student_choice == "6":
                create_student_report(students)
            else:
                print("Invalid choice.")

        elif choice == "2":
            print("\nBUSINESS SALES MENU")
            print("1. Show sales records")
            print("2. Revenue by region")
            print("3. Revenue by category")
            print("4. Product sales summary")
            print("5. Generate sales report")

            sales_choice = input("Enter your choice: ")

            if sales_choice == "1":
                print(sales.to_string(index=False))
            elif sales_choice == "2":
                sales_region_report(sales)
            elif sales_choice == "3":
                sales_category_report(sales)
            elif sales_choice == "4":
                sales_product_report(sales)
            elif sales_choice == "5":
                create_sales_report(sales)
            else:
                print("Invalid choice.")

        elif choice == "3":
            print("Thank you for using the system.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
