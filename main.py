from ingest import load_config
from engine import evaluate_config
import argparse
import pandas as pd
from datetime import datetime

parser = argparse.ArgumentParser(description="Compliance Gap Checker Agent")
parser.add_argument("--input", required=True, help="Path to config file")
parser.add_argument("--gpt-on-pass", action="store_true", help="Enable GPT for compliant fields")
args = parser.parse_args()

config = load_config(args.input)
results = evaluate_config(config, gpt_on_pass=args.gpt_on_pass)

print("\n--- Compliance Report ---\n")
for r in results:
    print(f"[{r['result']}] {r['control']}: {r['description']}")
    if r.get("remediation"):
        print("    → Remediation:", r["remediation"])
    if r.get("ai_remediation"):
        print("    → AI Recommendation:", r["ai_remediation"])

df = pd.DataFrame(results)
df.to_csv(f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv", index=False)