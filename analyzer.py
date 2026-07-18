print("="*25)
print("Enterprise Log Analyzer")
print("=========================")
info_count = 0
warning_count = 0 
error_count = 0 
failed_login_count = 0
total_logs =0

with open("logs/security.log", "r") as log_file:
    for line in log_file:
        total_logs += 1
        if "INFO" in line:
            info_count += 1
        if "WARNING" in line:
            warning_count += 1
        if "ERROR"  in line:
            error_count += 1
        if "Failed login" in line:
            failed_login_count += 1

print()
report = f"""
===============================
ENTERPRISE LOG ANALYZER REPORT
===============================

Total Logs :   {total_logs}
INFO : {info_count}
warning : {warning_count}
ERROR : {error_count}
Failed Login : {failed_login_count}

====================================
"""       

print(report)

with open("reports/security_report.txt", "w") as report_file:
    report_file.write(report)

