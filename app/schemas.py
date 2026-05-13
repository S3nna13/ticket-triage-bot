"""Classification taxonomy."""
from typing import Optional

TAXONOMY = {
    "categories": [
        {"name": "hardware", "description": "Physical device issues", "keywords": ["laptop", "monitor", "keyboard", "mouse", "printer"], "typical_resolution_time": "4 hours"},
        {"name": "software", "description": "Application or OS issues", "keywords": ["outlook", "teams", "office", "windows", "macos"], "typical_resolution_time": "2 hours"},
        {"name": "network", "description": "Connectivity issues", "keywords": ["wifi", "internet", "vpn", "dns", "slow"], "typical_resolution_time": "2 hours"},
        {"name": "email_calendar", "description": "Email or calendar issues", "keywords": ["email", "outlook", "calendar", "mailbox"], "typical_resolution_time": "1 hour"},
        {"name": "access_permissions", "description": "Access or permission issues", "keywords": ["access", "permission", "share", "folder"], "typical_resolution_time": "1 hour"},
        {"name": "printing", "description": "Printer issues", "keywords": ["printer", "print", "scanner"], "typical_resolution_time": "2 hours"},
        {"name": "vpn", "description": "VPN connectivity issues", "keywords": ["vpn", "remote", "connection"], "typical_resolution_time": "1 hour"},
        {"name": "mobile_device", "description": "Phone or tablet issues", "keywords": ["iphone", "android", "ipad", "mobile"], "typical_resolution_time": "2 hours"},
        {"name": "account_management", "description": "User account issues", "keywords": ["password", "account", "login", "mfa"], "typical_resolution_time": "30 minutes"},
        {"name": "other", "description": "Other issues", "keywords": [], "typical_resolution_time": "4 hours"},
    ],
    "priorities": [
        {"name": "critical", "description": "System down or multiple users affected", "response_sla": "15 minutes"},
        {"name": "high", "description": "Single user blocked from working", "response_sla": "1 hour"},
        {"name": "medium", "description": "Degraded functionality", "response_sla": "4 hours"},
        {"name": "low", "description": "Question or enhancement request", "response_sla": "24 hours"},
    ]
}

SUBCATEGORIES = {
    "hardware": ["laptop", "desktop", "monitor", "peripheral"],
    "software": ["application", "os", "browser"],
    "network": ["wifi", "ethernet", "vpn", "dns"],
    "email_calendar": ["email", "calendar", "contacts"],
    "access_permissions": ["file_share", "application_access", "role_change"],
    "printing": ["printer_hardware", "print_queue", "driver"],
    "vpn": ["connection", "authentication", "performance"],
    "mobile_device": ["enrollment", "app", "sync"],
    "account_management": ["password_reset", "unlock", "mfa"],
    "other": ["general"],
}
