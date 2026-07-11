# 🛡️ Windows Event Log Analyzer

A Python-based Windows Event Log Analysis tool designed for SOC Analysts, Blue Teamers, Incident Responders, and Cybersecurity students.

The tool reads Windows Event Logs directly from the Windows Event Viewer, extracts important security events, converts them into human-readable descriptions, and exports the results into a formatted Excel report for further investigation.

---

## 📌 Features

- Analyze Windows Event Logs
- Supports multiple log categories:
  - Application Logs
  - Security Logs
  - System Logs
  - Setup Logs
- Analyze all logs together
- Filter logs by specific Event IDs
- Human-readable Event Descriptions
- Export results to Excel (.xlsx)
- Automatic formatting of Excel report
- Displays:
  - Event ID
  - Description
  - Time Generated
  - Source
  - Computer Name
  - User
  - Event Category
  - Raw Event Data

---

## 📂 Project Structure

```
Windows-Event-Log-Analyzer/
│
├── windows1.py
├── README.md
└── requirements.txt
```

---

## 🛠 Technologies Used

- Python 3.x
- pandas
- pywin32
- openpyxl

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/YourUsername/Windows-Event-Log-Analyzer.git
```

Move into the project

```bash
cd Windows-Event-Log-Analyzer
```

Install dependencies

```bash
pip install pandas pywin32 openpyxl
```

---

## ▶️ Run the Project

```bash
python windows1.py
```

---

## 📖 How It Works

### Step 1

Choose which Windows Log you want to analyze.

```
1. Application
2. Security
3. System
4. Setup
5. All Logs
```

---

### Step 2

Optionally enter Event IDs.

Example:

```
4624,4625,4688
```

Leave blank to analyze every event.

---

### Step 3

The tool scans Windows Event Viewer.

---

### Step 4

Provide a filename.

Example

```
Security_Report.xlsx
```

---

### Step 5

The Excel report is automatically saved to your Desktop.

---

## 📊 Sample Report

The generated Excel report contains the following columns:

| Event ID | Description | Time | Source | User | Computer | Category | Event Data |
|----------|-------------|------|--------|------|----------|----------|------------|

---

## 🔍 Supported Security Event IDs

Some important Security Event IDs included:

| Event ID | Description |
|----------|-------------|
| 4624 | Successful Logon |
| 4625 | Failed Logon |
| 4634 | User Logoff |
| 4672 | Special Privileges Assigned |
| 4688 | Process Created |
| 4689 | Process Terminated |
| 4697 | Service Installed |
| 4720 | User Account Created |
| 4725 | User Account Disabled |
| 4726 | User Account Deleted |
| 4732 | Added to Security Group |
| 4733 | Removed from Security Group |
| 4740 | Account Locked |
| 4768 | Kerberos Authentication |
| 4771 | Kerberos Failure |
| 4800 | Workstation Locked |
| 4801 | Workstation Unlocked |
| 1102 | Audit Log Cleared |

---

## 💻 Example Output

```
=== Windows Log Analysis Tool ===

Select Log Type

1. Application
2. Security
3. System
4. Setup
5. All

Enter Event IDs:
4624,4625

Analyzing logs...

Success!
Report saved to Desktop.
```

---

## 🎯 Use Cases

- SOC Analyst Practice
- Windows Log Investigation
- Incident Response
- Blue Team Monitoring
- Digital Forensics
- Security Auditing
- Windows Event Log Reporting
- Cybersecurity Learning

---

## ⚠ Requirements

- Windows Operating System
- Administrator privileges (recommended)
- Python 3.9+

---

## 🚀 Future Improvements

- GUI Version (Tkinter or PyQt)
- CSV Export
- PDF Report Export
- Search by Username
- Search by Date Range
- Search by Computer Name
- Severity Classification
- IOC Detection
- MITRE ATT&CK Mapping
- Sigma Rule Detection
- Email Alert Integration
- Splunk Compatible Output

---

## 🤝 Contributing

Contributions are welcome.

If you have ideas for improvements or new features, feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Hitesh**

Aspiring SOC Analyst | Cybersecurity Enthusiast | Python Developer

GitHub: https://github.com/hitesh169
