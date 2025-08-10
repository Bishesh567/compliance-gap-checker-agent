#!/bin/bash
cd /mnt/data/compliance_checker_final
export $(grep -v '^#' .env | xargs)
python3 main.py --input config.json > output.log 2>&1