print("="*25)
print("Enterprise Log Analyzer")
print("=========================")
info_count = 0
warning_count = 0 
error_count = 0 
failed_login_count = 0
targeted_users = []
total_logs =0


try :
    with open("logs/security.log", "r") as log_file:
      for line in log_file:
        total_logs += 1
        if failed_login_count >= 5:
            security_status = "HIGH RISK"
        elif failed_login_count >=3:
            security_status = "MEDIUM RISK"
        else :
            security_status = "LOW RISK"

        if "INFO" in line:
            info_count += 1
        if "WARNING" in line:
            warning_count += 1
        if "ERROR"  in line:
            error_count += 1
        if "Failed login" in line:
            failed_login_count += 1
            parts=line.split()
            username = parts[-1]
            targeted_users.append(username)
except FileNotFoundError:
    print("Error: file was not found.")
    exit()
unique_users = sorted(set(targeted_users))
print()
report = f"""
===============================
ENTERPRISE LOG ANALYZER REPORT
===============================
Security Risk : {security_status}
Total Logs :   {total_logs}
INFO : {info_count}
warning : {warning_count}
ERROR : {error_count}
Failed Login : {failed_login_count}
Targeted username : {",".join(unique_users)}
====================================
"""       

print(report)

with open("reports/security_report.txt", "w") as report_file:
    report_file.write(report)

