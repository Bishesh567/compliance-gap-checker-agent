import openai
import os
from dotenv import load_dotenv
load_dotenv()

REMEDIATIONS = {
     "A.9.2.3": "Increase password length to at least 12 characters.",
    "A.13.1.1": "Enable the system firewall.",
    "A.9.1.2": "Disable SSH or limit it using firewall rules or VPN.",
    "A.9.1.4": "Change your password within 90 days",
    "A.9.1.5": "Please complete your account approval at your earliest convenience",
    "A.13.1.1 / AC-17 - Telnet Disabled" : "Close port 23 on the firewall or stop the Telnet service on the host.",
    "A.12.4.1 / AU-11 - Log Retention" : "Increase audit log retention period to at least 90 days.",
    "A.8.1.1 / CM-8 - Hostname Validity" : "Change the hostname from a default value to a unique and meaningful identifier and make name more than 3 character."
}

def get_remediation(control_id, control_description):
    return REMEDIATIONS.get(control_id)

def get_gpt_remediation(control_id, control_description):
    try:
        openai.api_key = os.getenv("OPENAI_API_KEY")
        prompt = (
            f"You are a cybersecurity compliance assistant.\n"
            f"Suggest a remediation for the following control or config field:\n\n"
            f"ID or Key: {control_id}\n"
            f"Description: {control_description}\n"
            f"Make the fix specific and actionable."
        )
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=200
        )
        return response.choices[0].message["content"].strip()
    except Exception as e:
        return f"⚠️ GPT error: {e}"