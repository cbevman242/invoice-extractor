from pathlib import Path
import pandas as pd
from src.report_generator import create_report
from src.assistant import run_assistant
from src.invoice_reader import create_invoice_data


def export_csv(df):
    """Save invoices to a CSV file."""

    output_folder = Path("output")
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "invoices.csv"

    df.to_csv(output_file, index=False)

    print(f"\nSuccessfully exported {len(df)} invoices to {output_file}")


def main():
    invoices = create_invoice_data()
    df = pd.DataFrame(invoices)

    create_report(df)
    export_csv(df)

    run_assistant(df)


if __name__ == "__main__":
    main()