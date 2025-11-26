# 🪟 Windows Log Analysis Tool

A Python-based utility for **extracting, analyzing, and exporting** Windows Event Logs into a formatted Excel file with detailed descriptions of events.

---

## 📌 Features
- **Supports Multiple Log Types**:
  - Application (Program errors and warnings)
  - Security (Authentication and account events)
  - System (Windows service and driver events)
  - Setup (Windows update and installation events)
  - All logs combined
- **Event ID Mapping**: Translates event IDs into human-readable descriptions.
- **Custom Filtering**: Analyze specific Event IDs or all events.
- **Excel Export**: Saves the output in a neatly formatted Excel file on your Desktop.
- **User Prompts**: Interactive selection for log types and event IDs.

---

## 📂 File Structure
```
windows1.py   # Main script for log analysis
README.md     # Project documentation
```

---

## ⚙️ Requirements
- **Python 3.x**
- Install dependencies:
```bash
pip install pandas pywin32 openpyxl
```

---

## ▶️ Usage
1. **Run as Administrator** to access all log types (especially Security logs).
2. Open **PowerShell** or **Command Prompt** and navigate to the script folder:
```bash
cd path\to\folder
```
3. Run the script:
```bash
python windows1.py
```
4. Follow prompts:
   - Choose the log type.
   - Enter specific Event IDs (comma-separated) or leave blank for all.
   - Enter filename or use the default suggestion.
5. The generated Excel file will be saved on your **Desktop**.

---

## 📊 Output
The Excel file contains:
- Event ID
- Description
- Time
- Source
- Computer
- User
- Category
- Event Data

Formatted with:
- Auto-sized columns
- Frozen header row

---

## 🔒 Permissions
Some logs require elevated privileges.  
**Tip**: Right-click PowerShell and select **Run as Administrator**.

---

## 💡 Example Run
```
=== Windows Log Analysis Tool ===
Available log types:
1. Application
2. Security
3. System
4. Setup
5. All

Enter the number of the log type you want to analyze: 2
Enter Event IDs to analyze (comma separated, or leave blank for all): 4624, 4625
Analyzing logs...
Success! Report saved to your Desktop: Windows_Logs_Security_20250813_153000.xlsx
```

---

## 🛠 Troubleshooting
- **PermissionError** → Close Excel before saving.
- **Missing Packages** → Install via:
```bash
pip install pandas pywin32 openpyxl
```
- **No Events Found** → Ensure the Event IDs exist for the chosen log type.

---

## 📜 License
MIT License  
Author: Hitesh Agarwal
