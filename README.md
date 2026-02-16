# Lead Intelligence Dashboard 

A smart, decision-focused **Lead Qualification & Management System** designed for sales teams and admins to **prioritize, act, and track leads efficiently**.

This project demonstrates how automated lead intelligence and human decision-making can work together in a real-world CRM-style workflow.

---

## Key Features

###  Automated Lead Qualification
- Leads are classified as **HOT / WARM / COLD** using a client-side qualification engine.
- The final priority is synced and stored in the backend.

###  Admin Dashboard (Core Focus)
- Clean, scan-friendly executive dashboard
- At-a-glance summary cards (HOT / WARM / COLD / Total)
- Excel-like leads table for fast decision-making

###  Manual Priority Override
- Admins can override automated priorities when needed
- Changes are persisted instantly and reflected across the dashboard

###  Action-Based Workflow Intelligence
- Clicking **Send Email** automatically updates lead status
- Leads move from **COLD → WARM** once contacted
- No extra admin clicks required

###  Activity Timeline (Per Lead)
- Tracks admin actions in real time:
  -  Lead viewed
  -  Email sent
  -  Priority changed
- Helps admins understand what happened with each lead

###  Smart Filtering
- One-click filters for **All / HOT / WARM / COLD**
- Allows admins to focus on high-priority leads instantly

###  CSV Export
- Export all or filtered leads with one click
- Useful for reporting, follow-ups, or external tools

---

## Design Philosophy

> **Smart ≠ Complex**  
> Smart systems reduce thinking, explain decisions, and suggest actions.

This dashboard is intentionally:
- Minimal
- Familiar
- Action-oriented
- Free of unnecessary charts or technical noise

---

## Tech Stack

### Frontend
- HTML
- Tailwind CSS (CDN, for rapid prototyping)
- Vanilla JavaScript

### Backend
- Python
- Flask
- MySQL

---

## Project Structure

project-root/
│
├── backend/
│ ├── app.py
│ ├── config.py
│ ├── db.py
│ ├── routes/
│ │ └── leads.py
│ └── templates/
│ └── admin-dashboard.html
│
└── README.md


Demo Flow (Recommended)

Open dashboard (home page)

Review HOT / WARM / COLD summary

Filter by HOT leads

Open a lead

View answers and activity timeline

Click Send Email

Observe automatic status update

Override priority manually

Export CSV