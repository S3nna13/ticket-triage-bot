# ticket-triage-bot

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An LLM-powered IT ticket classifier and first-response generator.

## How It Works

```
Ticket → Classifier (Claude) → Responder → TriageResult
```

## API Reference

### POST /triage

```bash
curl -X POST http://localhost:8000/triage   -H "Content-Type: application/json"   -d '{"subject": "Outlook crashing", "body": "Outlook crashes on startup"}'
```

### GET /taxonomy

Returns the full classification taxonomy.

## Classification Taxonomy

| Category | Description | Typical SLA |
|----------|-------------|-------------|
| hardware | Physical devices | 4 hours |
| software | Applications/OS | 2 hours |
| network | Connectivity | 2 hours |
| email_calendar | Email/calendar | 1 hour |
| access_permissions | Access/permissions | 1 hour |
| printing | Printer issues | 2 hours |
| vpn | VPN connectivity | 1 hour |
| mobile_device | Phone/tablet | 2 hours |
| account_management | Accounts/passwords | 30 min |
| other | General | 4 hours |

## Integration Ideas

- Webhook from ServiceNow/Jira
- Email trigger (parse incoming support emails)
- Slack bot integration

## License

MIT License — see [LICENSE](LICENSE)
