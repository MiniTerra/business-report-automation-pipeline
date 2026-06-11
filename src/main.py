import logging

from config import INPUT_FOLDER, DB_PATH
from file_loader import load_sales_files
from cleaner import clean_sales_data
from database import save_to_database
from report_generator import (
    analyze_sales,
    generate_summary_report,
    save_summary_report,
    save_csv_reports,
    save_validation_errors,
    save_duplicate_orders
)


logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    try:
        logging.info("Pipeline started")

        df = load_sales_files(INPUT_FOLDER)

        clean_df, duplicate_orders_df, invalid_rows_df, invalid_rows_count = clean_sales_data(df)

        save_to_database(clean_df, DB_PATH)

        logging.info("Cleaned data saved to database.")

        if invalid_rows_count > 0:
            logging.warning(f"Invalid rows removed: {invalid_rows_count}")
        else:
            logging.info("No invalid rows found")

        results = analyze_sales(clean_df)

        report = generate_summary_report(results, invalid_rows_count)

        save_summary_report(report)
        logging.info("Summary report generated.")

        save_csv_reports(results)
        logging.info("CSV reports generated.")

        save_validation_errors(invalid_rows_df)
        logging.info("Validation errors CSV report generated.")

        save_duplicate_orders(duplicate_orders_df)
        logging.info("Duplicate orders saved.")

        logging.info("Pipeline finished successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        print(f"Error: {e}")


if __name__ == "__main__":
    main()