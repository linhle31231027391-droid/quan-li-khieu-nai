{
    "name": "Thuc Linh CRM Service",
    "summary": "CRM KPI and customer complaint management",
    "version": "19.0.1.0.0",
    "category": "Sales/CRM",
    "author": "Thuc Linh",
    "license": "LGPL-3",
    "depends": ["crm", "mail"],
    "data": [
        "security/ir.model.access.csv",
        "data/complaint_sequence.xml",
        "views/complaint_ticket_views.xml",
        "views/crm_lead_views.xml",
        "views/crm_dashboard_views.xml",
        "views/menu_views.xml",
    ],
    "application": True,
    "installable": True,
}
