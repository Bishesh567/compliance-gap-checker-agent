#!/bin/bash
DATE=$(date +%Y-%m-%d)
python3 main.py --input config_samples/config1.json > logs/compliance_report_$DATE.txt
