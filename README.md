# compliance-gap-checker-agent

Overview
The Compliance Gap Checker Agent is a security compliance automation tool that audits system configurations against recognized frameworks such as ISO 27001, NIST 800-53, and CIS Controls. It autonomously detects misconfigurations, maps them to relevant compliance controls, and generates actionable remediation suggestions using AI.

Key Features
- Automated Compliance Checks – Validate configurations against multiple frameworks
- Multi-format Parsing – Supports JSON, YAML, and CSV
- Gap Detection Engine – Identifies non-compliance issues in real time
- AI-Powered Remediation – GPT-4 integration for context-aware recommendations
- Interactive Dashboard – Compliance scores, risk levels, and exportable reports
- Automation & Scheduling – Run on demand or at scheduled intervals
- Integrations – Optional Jira/ServiceNow ticket creation for remediation tasks

Tech Stack
- Language: Python 3.10+
- AI Model: GPT-4 (via OpenAI API)
- Libraries: PyYAML, Pandas, Schedule, Streamlit/Dash, Requests
- Supported Formats: JSON, YAML, CSV

Project Structure
.
├── config_ingestor.py         # Multi-format configuration ingestion
├── rule_engine.py             # Compliance validation logic
├── gap_detection.py           # Gap detection and reporting
├── gpt4_remediation.py        # AI remediation suggestions
├── dashboard/                 # Streamlit/Dash UI
├── configs/                   # Example configuration files
├── reports/                   # Generated compliance reports
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation

Installation
1. Clone Repository:
git clone https://github.com/yourusername/compliance-gap-checker.git
cd compliance-gap-checker

2. Install Dependencies:
pip install -r requirements.txt

3. (Optional) Set Up GPT-4 API Key:
export OPENAI_API_KEY="your_api_key_here"

Usage

1. Parse a Configuration File:
python config_ingestor.py configs/server_config.yaml
Output: Parsed config data printed in JSON format.

2. Run Compliance Check:
python rule_engine.py configs/server_config.json
Example Output:
[!] Gap Detected: Password length is 6 characters (Required: ≥12)
[+] Compliant: Firewall is enabled

3. Get AI Remediation Suggestions:
from gpt4_remediation import get_remediation_suggestion
issue = "Port 22 is open to the public without firewall rules."
print(get_remediation_suggestion(issue))

4. Launch Dashboard:
streamlit run dashboard.py

Contributing
1. Fork the repository
2. Create a feature branch (git checkout -b feature-name)
3. Commit your changes
4. Open a Pull Request

Contact
For questions or feature requests, open a GitHub issue or contact: rana.bishesh.5@gmail.com
