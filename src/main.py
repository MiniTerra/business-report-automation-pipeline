from config import INPUT_FOLDER, DB_PATH
from file_loader import load_sales_files
from cleaner import clean_sales_data
from database import save_to_database
from report_generator import (
    analyze_sales,
    generate_summary_report,
    save_summary_report,
    save_csv_reports,
    save_validation_errors
)


def main():
    try:
        df = load_sales_files(INPUT_FOLDER)

        clean_df, invalid_rows_df, invalid_rows_count = clean_sales_data(df)

        save_to_database(clean_df, DB_PATH)

        print("Cleaned data saved to database.")
        print(f"Invalid rows removed: {invalid_rows_count}")

        results = analyze_sales(clean_df)

        report = generate_summary_report(results, invalid_rows_count)

        save_summary_report(report)
        print("Summary report generated.")

        save_csv_reports(results)
        print("CSV reports generated.")

        save_validation_errors(invalid_rows_df)
        print("Validation errors CSV report generated.")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()