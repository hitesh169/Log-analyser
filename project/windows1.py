import pandas as pd
import win32evtlog
import os
import sys
from datetime import datetime

# Enhanced Event ID mappings with more detailed descriptions
EVENT_ID_MAPPINGS = {
    'Application': {
        2: "Windows Setup - Initial setup phase began (System preparation)",
        4: "Windows Setup - Feature installation started (Adding Windows components)",
        100: "Windows Setup - Successful installation (Component installed correctly)",
        200: "Windows Setup - Installation failure (Component failed to install)",
        300: "Windows Setup - Operation completed (Setup process finished)",
        101: "Windows Setup - Rollback initiated (Reverting changes)",
        102: "Windows Setup - Rollback completed (System restored to previous state)",
        103: "Windows Setup - Driver installation started (Hardware driver setup)",
        400: "Windows Setup - Driver installed successfully (Hardware now available)",
        401: "Windows Setup - Driver installation failed (Hardware may not work)",
        1000: "Application Crash - Program terminated unexpectedly (Faulting module: %s)",
        1001: "Windows Error Reporting - Crash data collected (Dump file: %s)",
        1002: "Application Hang - Program stopped responding (Timeout: %s seconds)",
        1004: "Application Error - Dialog box displayed (Message: %s)",
        1026: ".NET Runtime Error - Unhandled exception (Exception: %s)",
        1309: "ASP.NET Error - Web application failure (IIS Site: %s)",
        11707: "MSI Installer - Software installed (Product: %s)",
        11708: "MSI Installer - Installation failed (Product: %s, Reason: %s)",
        11724: "MSI Installer - Software removed (Product: %s)",
        9020: "COM/DCOM Error - Component failure (CLSID: %s, Operation: %s)",
        9031: "Dependency Error - Missing component (Required: %s)"
    },
    'Security': {
        1: "Security Center - System health check (Status: %s)",
        4624: "Successful Logon - Account authenticated (Account: %s, Logon Type: %s)",
        4625: "Failed Logon - Invalid credentials (Account: %s, Status: %s)",
        4634: "Account Logoff - Session ended (Account: %s, Duration: %s)",
        4647: "User Logoff - Manual session termination (Account: %s)",
        4672: "Special Privileges - Admin rights assigned (Account: %s, Privileges: %s)",
        4688: "Process Creation - New program launched (Process: %s, PID: %s)",
        4689: "Process Termination - Program ended (Process: %s, Exit Code: %s)",
        4697: "Service Installed - New Windows service (Service: %s)",
        4720: "Account Created - New user account (Account: %s)",
        4722: "Account Enabled - User activated (Account: %s)",
        4723: "Password Change Attempt - Credential modification (Account: %s)",
        4724: "Password Reset Attempt - Admin credential reset (Account: %s)",
        4725: "Account Disabled - User deactivated (Account: %s)",
        4726: "Account Deleted - User removed (Account: %s)",
        4732: "Group Membership Added - User added to group (Account: %s, Group: %s)",
        4733: "Group Membership Removed - User removed from group (Account: %s, Group: %s)",
        4740: "Account Lockout - Too many failed attempts (Account: %s)",
        4768: "Kerberos Ticket Request - Authentication ticket (Account: %s)",
        4769: "Kerberos Service Ticket - Resource access ticket (Service: %s)",
        4771: "Kerberos Pre-auth Failed - Domain auth problem (Account: %s)",
        4776: "Domain Controller Auth - DC login attempt (Account: %s)",
        4781: "Account Renamed - User account name change (Old: %s, New: %s)",
        4798: "Group Membership Enumeration - Group members listed (Group: %s)",
        4800: "Workstation Locked - Screen locked (Account: %s)",
        4801: "Workstation Unlocked - Screen unlocked (Account: %s)",
        4816: "RPC Violation - Suspicious remote call (Process: %s)",
        4902: "Audit Policy Created - New monitoring rule (Policy: %s)",
        4904: "Event Source Registered - New logging source (Source: %s)",
        4912: "Audit Policy Changed - Monitoring modified (Policy: %s)",
        4627: "Group Enumeration - Group membership checked (Account: %s)",
        1102: "Audit Log Cleared - Security logs erased (By: %s)"
    },
    'System': {
        1: "System Event - General system message (Details: %s)",
        6005: "Event Log Started - System booted (Time: %s)",
        6006: "Event Log Stopped - System shutdown (Time: %s)",
        6008: "Unexpected Shutdown - System crashed (Last boot: %s)",
        6009: "OS Version - System information (Version: %s)",
        6013: "Uptime Report - System availability (Duration: %s)",
        7000: "Service Start Failure - Could not start (Service: %s, Error: %s)",
        7001: "Service Dependency - Required service missing (Service: %s, Needs: %s)",
        7022: "Service Hang - Service not responding (Service: %s)",
        7034: "Service Crash - Unexpected termination (Service: %s)",
        7035: "Service Control - Start/Stop command (Service: %s, Action: %s)",
        7036: "Service State Change - Status update (Service: %s, State: %s)",
        7040: "Service Config Change - Startup type modified (Service: %s, Type: %s)",
        7045: "New Service Installed - Service added (Service: %s)",
        8003: "Network Disconnect - Drive mapping lost (Share: %s)",
        41: "Kernel Power - Critical system crash (Bugcheck: %s)",
        55: "NTFS Corruption - Filesystem error (Volume: %s)"
    },
    'Setup': {
        2: "Setup Phase 1 - Initialization started (Components: %s)",
        4: "Setup Phase 2 - Feature selection (Selected: %s)",
        100: "Setup Success - Component installed (Component: %s)",
        200: "Setup Failure - Installation error (Component: %s, Error: %s)",
        300: "Setup Complete - Process finished (Duration: %s)",
        101: "Setup Rollback - Reverting changes (Phase: %s)",
        102: "Rollback Complete - System restored (Time: %s)",
        103: "Driver Setup - Installing hardware (Driver: %s)",
        400: "Driver Success - Hardware ready (Driver: %s)",
        401: "Driver Failure - Problem detected (Driver: %s, Error: %s)"
    }
}

def get_event_description(log_type, event_id, event_data):
    """Get detailed event description with inserted strings"""
    template = EVENT_ID_MAPPINGS.get(log_type, {}).get(event_id, "Unknown event (ID: %d)")
    
    try:
        if '%' in template:
            # Insert available data into the description
            inserts = event_data.StringInserts or []
            return template % tuple(inserts[:template.count('%')])
        return template
    except:
        return template

def analyze_logs(log_type, event_ids):
    server = None  # local computer
    hand = win32evtlog.OpenEventLog(server, log_type)
    flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ
    
    events = []
    
    try:
        while True:
            records = win32evtlog.ReadEventLog(hand, flags, 0)
            if not records:
                break
            
            for record in records:
                if record.EventID in event_ids or not event_ids:
                    event_time = record.TimeGenerated.Format()
                    event_desc = get_event_description(log_type, record.EventID, record)
                    
                    events.append({
                        'Event ID': record.EventID,
                        'Description': event_desc,
                        'Time': event_time,
                        'Source': record.SourceName,
                        'Computer': record.ComputerName,
                        'User': record.StringInserts[0] if record.StringInserts else 'N/A',
                        'Category': record.EventCategory,
                        'Event Data': ' | '.join(record.StringInserts) if record.StringInserts else 'N/A'
                    })
                    
    except Exception as e:
        print(f"Error reading logs: {e}")
    finally:
        win32evtlog.CloseEventLog(hand)
    
    return events

def save_to_excel(data, filename):
    try:
        df = pd.DataFrame(data)
        if not filename.endswith('.xlsx'):
            filename += '.xlsx'
        
        # Get the desktop path for saving
        desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        full_path = os.path.join(desktop, filename)
        
        # Ensure the directory exists
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        # Create a Pandas Excel writer
        writer = pd.ExcelWriter(full_path, engine='openpyxl')
        
        # Convert DataFrame to Excel
        df.to_excel(writer, index=False, sheet_name='Log Analysis')
        
        # Get workbook and worksheet for formatting
        workbook = writer.book
        worksheet = writer.sheets['Log Analysis']
        
        # Set column widths
        worksheet.column_dimensions['A'].width = 10  # Event ID
        worksheet.column_dimensions['B'].width = 60  # Description
        worksheet.column_dimensions['C'].width = 25  # Time
        worksheet.column_dimensions['D'].width = 20  # Source
        worksheet.column_dimensions['E'].width = 20  # Computer
        worksheet.column_dimensions['F'].width = 20  # User
        worksheet.column_dimensions['G'].width = 15  # Category
        worksheet.column_dimensions['H'].width = 40  # Event Data
        
        # Freeze header row
        worksheet.freeze_panes = 'A2'
        
        # Save the Excel file
        writer.close()
        
        print(f"\nSuccess! Report saved to your Desktop: {full_path}")
    except PermissionError:
        print("\nError: Could not save file. Please close the Excel file if it's open.")
    except Exception as e:
        print(f"\nError saving report: {str(e)}")
        print(f"Attempted path: {full_path}")

def main():
    print("\n=== Windows Log Analysis Tool ===")
    print("This tool extracts and analyzes Windows event logs with detailed descriptions.")
    
    # Check for admin privileges
    try:
        if not os.getuid() == 0:
            print("\nNote: Some logs may require administrator privileges for full access.")
    except:
        pass  # Windows doesn't have os.getuid()
    
    print("\nAvailable log types:")
    print("1. Application (Program errors and warnings)")
    print("2. Security (Authentication and account events)")
    print("3. System (Windows service and driver events)")
    print("4. Setup (Windows update and installation events)")
    print("5. All (Analyze all available log types)")
    
    try:
        log_choice = input("\nEnter the number of the log type you want to analyze: ").strip()
        
        log_types = {
            '1': 'Application',
            '2': 'Security',
            '3': 'System',
            '4': 'Setup',
            '5': 'All'
        }
        
        if log_choice not in log_types:
            print("Invalid choice. Please select a number between 1-5.")
            return
        
        log_type = log_types[log_choice]
        
        if log_type != 'All':
            print(f"\nAvailable Event IDs for {log_type} logs:")
            for event_id, desc in EVENT_ID_MAPPINGS[log_type].items():
                print(f"{event_id}: {desc.split('(')[0].strip()}")
        
        event_ids_input = input("\nEnter Event IDs to analyze (comma separated, or leave blank for all): ").strip()
        event_ids = []
        for eid in event_ids_input.split(','):
            eid = eid.strip()
            if eid.isdigit():
                event_ids.append(int(eid))
            elif eid:
                print(f"Note: Skipping invalid Event ID '{eid}'")
        
        print(f"\nAnalyzing logs for Event IDs: {', '.join(map(str, event_ids)) if event_ids else 'All events'}...")
        
        if log_type == 'All':
            events = []
            for lt in ['Application', 'Security', 'System', 'Setup']:
                events.extend(analyze_logs(lt, event_ids))
        else:
            events = analyze_logs(log_type, event_ids)
        
        if not events:
            print("\nNo matching events found with the specified criteria.")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_filename = f"Windows_Logs_{log_type}_{timestamp}.xlsx"
        filename = input(f"\nEnter filename to save report (default: {default_filename}): ").strip()
        filename = filename if filename else default_filename
        
        save_to_excel(events, filename)
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
    except Exception as e:
        print(f"\nAn error occurred: {str(e)}")

if __name__ == "__main__":
    # Check for required packages
    try:
        import pandas as pd
        import win32evtlog
        from openpyxl import Workbook
        main()
    except ImportError as e:
        print(f"\nError: Missing required package - {e.name}")
        print("Please install dependencies using: pip install pandas pywin32 openpyxl")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {str(e)}")
