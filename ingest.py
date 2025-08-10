import json
import yaml
import csv
import os
import ast

def load_config(file):
    if hasattr(file, 'name'):
        ext = os.path.splitext(file.name)[-1].lower()
    else:
        ext = os.path.splitext(file)[-1].lower()

    if ext == '.json':
        return json.load(file) if hasattr(file, 'read') else json.load(open(file))
    elif ext in ['.yaml', '.yml']:
        content = file.read().decode('utf-8') if hasattr(file, 'read') else open(file).read()
        return yaml.safe_load(content)
    elif ext == '.csv':
        config = {}
        lines = file.read().decode('utf-8').splitlines() if hasattr(file, 'read') else open(file).read().splitlines()
        reader = csv.reader(lines)
        for row in reader:
            if len(row) == 2:
                key, value = row
                value = value.strip()
                if value.startswith("[") and value.endswith("]"):
                    try:
                        config[key] = ast.literal_eval(value)
                    except:
                        config[key] = []
                else:
                    config[key] = value
        return config
    else:
        raise ValueError(f"Unsupported file format: {ext}")