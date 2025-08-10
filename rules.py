def check_password_min_length(config):
    value = config.get("password_min_length")

    if value is None or value == "":
        return None
    try:
        return int(value) >= 12
    except (ValueError, TypeError):
        return None
    
        

#def check_firewall_enabled(config):
#    if "firewall_enabled" not in config:
#        return None
#    return str(config.get("firewall_enabled", "")).lower() in ["true", "yes", "1"]

#def check_ssh_disabled(config):
#    if "ssh_enabled" not in config:
#        return None
#    return str(config.get("ssh_enabled", "")).lower() in ["false", "no", "0"]

#def check_password_expiry(config):
#    if "password_expiry" not in config:
#        return None
#    return int(config.get("password_expiry", 0)) <= 90

#def check_account_approval(config):
#    if "account_approval" not in config:
#        return None
#    return str(config.get("account_approval")).lower() in ["true", "yes", "1"]

#def check_telnet_disabled(config):
#    if "open_ports" not in config:
#        return None
#    open_ports = config.get("open_ports", [])
#    open_ports = [int(p) for p in open_ports]
#    return 23 not in open_ports

#def check_log_retention(config):
#    if "log_retention_days" not in config:
#        return None
#    days = int(config.get("log_retention_days", 0))
#    return days >= 90

#def check_hostname_valid(config):
#    if "hostname" not in config:
#        return None
#    default_names = ["localhost", "ubuntu", "admin-pc", "user-pc", "pc", "test"]
#    hostname = config.get("hostname", "").lower()
#    return hostname not in default_names and len(hostname) > 3


def check_firewall_enabled(config):
    value = config.get("firewall_enabled")
    if value is None or value == "":
        return None
    return str(value).lower() in ["true", "yes", "1"]

def check_ssh_disabled(config):
    value = config.get("ssh_enabled")
    if value is None or value == "":
        return None
    return str(value).lower() in ["false", "no", "0"]

def check_password_expiry(config):
    value = config.get("password_expiry")
    if value is None or value == "":
        return None
    try:
        return int(value) <= 90
    except (ValueError, TypeError):
        return None

def check_account_approval(config):
    value = config.get("account_approval")
    if value is None or value == "":
        return None
    return str(value).lower() in ["true", "yes", "1"]

def check_telnet_disabled(config):
    value = config.get("open_ports")
    if not value:
        return None
    try:
        open_ports = [int(p) for p in value]
        return 23 not in open_ports
    except (ValueError, TypeError):
        return None

def check_log_retention(config):
    value = config.get("log_retention_days")
    if value is None or value == "":
        return None
    try:
        return int(value) >= 90
    except (ValueError, TypeError):
        return None

def check_hostname_valid(config):
    value = config.get("hostname")
    if value is None or not isinstance(value, str) or value.strip() == "":
        return None
    default_names = ["localhost", "ubuntu", "admin-pc", "user-pc", "pc", "test"]
    hostname = value.lower().strip()
    return hostname not in default_names and len(hostname) > 3




RULES = {
    "A.9.2.3": {
        "description": "Password must be at least 12 characters",
        "func": check_password_min_length,
        "key": "password_min_length"
    },
    "A.13.1.1": {
        "description": "Firewall must be enabled",
        "func": check_firewall_enabled,
        "key": "firewall_enabled"
    },
    "A.9.1.2": {
        "description": "SSH access must be disabled or restricted",
        "func": check_ssh_disabled,
        "key": "ssh_enabled"
    },
    "A.9.1.4": {
        "description": "Password must be changed within 90 days",
        "func": check_password_expiry,
        "key": "password_expiry"
    },
    "A.9.1.5": {
        "description": "Account must be approved",
        "func": check_account_approval,
        "key": "account_approval"
    },
    
    "A.13.1.1 / AC-17 - Telnet Disabled" : {
    "description": "Telnet (port 23) must be disabled",
    "func": check_telnet_disabled,
    "key": "open_ports"
    },
    
    "A.12.4.1 / AU-11 - Log Retention" : {
    "description": "Audit logs must be retained for at least 90 days",
    "func": check_log_retention,
    "key" : "log_retention_days"
    },
    
    "A.8.1.1 / CM-8 - Hostname Validity" : {
    "description": "System must have a valid, unique hostname (not default)",
    "func": check_hostname_valid,
    "key" : "hostname"
}

}