import pandas as pd
import os



def generate_report(report_data, output_path):
    """
    Generate CSV report.
    """

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    report_df = pd.DataFrame(report_data)
    report_df.to_csv(output_path, index=False)

    print(f"Report generated: {output_path}")