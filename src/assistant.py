from src.report_generator import create_report


def show_high_value_invoices(df, threshold):
    """Show invoices greater than or equal to a chosen amount."""

    high_value = df[df["Total"] >= threshold]

    print("\nHIGH VALUE INVOICES")
    print("=" * 40)
    print(f"Threshold: ${threshold:.2f}")

    if high_value.empty:
        print("No high-value invoices found.")
    else:
        print(high_value[["Vendor", "Invoice Number", "Total", "Status"]])


def show_sorted_invoices(df):
    """Display invoices from highest to lowest value."""

    sorted_df = df.sort_values(by="Total", ascending=False)

    print("\nINVOICES SORTED BY VALUE")
    print("=" * 40)

    print(sorted_df[["Vendor", "Invoice Number", "Total", "Status"]])

def run_assistant(df):
    """Allow the user to ask multiple invoice questions."""

    print("\nINVOICE ASSISTANT")
    print("=" * 40)
    print("Type 'help' to see available commands.")
    print("Type 'quit' to exit.")

    while True:
        command = input("\nChoose a command: ").strip().lower()

        if command == "quit":
            print("Closing invoice assistant.")
            break

        elif command == "help":
            print("\nAVAILABLE COMMANDS")
            print("=" * 40)
            print("report  - Show invoice summary")
            print("high    - Show invoices above a chosen amount")
            print("sorted  - Show invoices from highest to lowest")
            print("vendors - Show total invoice value by vendor")
            print("quit    - Exit the assistant")

        elif command == "report":
            create_report(df)

        elif command == "high":
            try:
                threshold = float(
                    input("Enter high-value invoice threshold: $")
                )
                show_high_value_invoices(df, threshold)
            except ValueError:
                print("Please enter a valid number.")

        elif command == "sorted":
            show_sorted_invoices(df)

        elif command == "vendors":
            vendor_totals = (
                df.groupby("Vendor")["Total"]
                .sum()
                .sort_values(ascending=False)
            )

            print("\nTOTALS BY VENDOR")
            print("=" * 40)

            for vendor, total in vendor_totals.items():
                print(f"{vendor}: ${total:.2f}")

        else:
            print("Unknown command. Type 'help' to see available commands.")