#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd
import smtplib
import os
from email.message import EmailMessage


try:
    backup_data = {
        "Server": ["SRV01", "SRV02", "SRV03", "SRV04", "SRV05"],
        "Backup_Status": ["Success", "Failed", "Success", "Failed", "Success"],
        "Duration_minutes": [45, 60, 50, 75, 40],
        "Storage_GB": [100, 150, 120, 200, 110]
    }

    df = pd.DataFrame(backup_data)

    total_jobs = len(df)
    successful_jobs = df[df["Backup_Status"] == "Success"]
    failed_jobs = df[df["Backup_Status"] == "Failed"]

    print("DAILY BACKUP REPORT")
    print("-------------------")
    print("Total Jobs:", total_jobs)
    print("Successful Jobs:", len(successful_jobs))
    print("Failed Jobs:", len(failed_jobs))

    df.to_csv("backup_report.csv",index=False)

    print("\nBackup CSV report generated successfully.")

    successful_jobs.to_csv("successful_jobs.csv",index=False)

    print("Success report generated")


    sender_email = os.environ.get("GMAIL_USER")
    sender_password = os.environ.get("GMAIL_APP_PASSWORD")
    receiver_email="19l31a04m0@gmail.com"
    if not sender_email or not sender_password:
            raise ValueError("Gmail credentials are missing.")
    msg=EmailMessage()
    msg["Subject"]="Backup Reports"
    msg["From"]=sender_email
    msg["To"]=receiver_email
    if not failed_jobs.empty:
        msg.set_content("""
        Hello Team!

        Please find the attached reports!

        1. Backup Report
        2. Backup Success Report
        3. Backup Failed Report

        Regards,
        Shameer

        """)
    else:
        msg.set_content("""
        Hello Team!

        Please find the attached reports!

        1. Backup Report
        2. Backup Success Report

        No backup failures were detected

        Regards,
        Shameer

        """)

    with open("backup_report.csv","rb") as file:
        file_data=file.read()
        msg.add_attachment(
            file_data,
            maintype="text",
            subtype="csv",
            filename="backup_report.csv"
    )
    with open("successful_jobs.csv","rb") as file:
        file_data=file.read()
        msg.add_attachment(
            file_data,
            maintype="text",
            subtype="csv",
            filename="successful_jobs.csv"
        )
    if not failed_jobs.empty:
        print("\n Failed Backup Jobs")
        print(failed_jobs)
        failed_jobs.to_csv("failed_backup_report.csv",index=False)
        print("\nFailure report generated successfully")
        with open("failed_backup_report.csv","rb") as file:
            file_data=file.read()
            msg.add_attachment(
                file_data,
                maintype="text",
                subtype="csv",
                filename="failed_backup_report.csv"
        )     
    else:
        print("\nNo backup failures detected.")
        print("No failure alert email required.")

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email,sender_password)
        server.send_message(msg)
        print("\nDaily backup report email sent successfully!") 



except Exception as e:
    print("Error Occured",e)



# In[ ]:





# In[ ]:




