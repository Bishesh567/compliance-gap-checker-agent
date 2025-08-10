from rules import RULES
from remediation import get_remediation, get_gpt_remediation, REMEDIATIONS

def evaluate_config(config, gpt_on_pass=False):
    results = []
    matched_keys = set()

    for control, rule in RULES.items():
        result = rule["func"](config)
        if result is None:
            continue
        matched_keys.add(rule.get("key"))

        static_fix = get_remediation(control, rule["description"])
        gpt_fix = None

        if result is False and control in REMEDIATIONS:
            gpt_fix = get_gpt_remediation(control, rule["description"])
        elif result is True and gpt_on_pass:
            gpt_fix = get_gpt_remediation(control, rule["description"])

        results.append({
            "control": control,
            "description": rule["description"],
            "result": "Compliant" if result else "Non-Compliant",
            "remediation": static_fix if result is False else None,
            "ai_remediation": gpt_fix
        })

    for key in config:
        if key not in matched_keys:
            value = str(config[key])
            suggestion = get_gpt_remediation(key, f"Field value: {value}")
            results.append({
                "control": f"GPT-{key}",
                "description": f"Unmatched config field: {key}",
                "result": "Needs Review",
                "remediation": None,
                "ai_remediation": suggestion
            })

    return results