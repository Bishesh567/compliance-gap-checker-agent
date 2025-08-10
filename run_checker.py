import datetime
import os
from ingest import load_config
from engine import evaluate_config
import pandas as pd

# Path to your config file
CONFIG_PATH = r"C:\Users\ranab\OneDrive\Desktop\gap_analysis\config_samples\partial_compliance.json"
# Path to save reports
REPORTS_DIR = r"C:\Users\ranab\OneDrive\Desktop\gap_analysis\config_samples\reports"

os.makedirs(REPORTS_DIR, exist_ok=True)

def main():
    try:
        config = load_config(CONFIG_PATH)
        results = evaluate_config(config)

        # Save CSV
        date_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M")
        csv_path = os.path.join(REPORTS_DIR, f"compliance_report_{date_str}.csv")
        pd.DataFrame(results).to_csv(csv_path, index=False)

        print(f"✅ Compliance report saved: {csv_path}")

    except Exception as e:
        print(f"❌ Error running compliance checker: {e}")

if __name__ == "__main__":
    main()
