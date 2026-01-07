# This script updates a Google Sheets timesheet with the current date and a task entered by the user.
# It uses the gspread library to interact with Google Sheets and tkinter for user input.
# pip install gspread google-auth (install these packages if not already installed)


import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import tkinter as tk
from tkinter import simpledialog

SERVICE_ACCOUNT_FILE = r"credentials.txt"
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
client = gspread.authorize(creds)

SHEET_ID = '1jZnnD-UDzZp--kxOfdbJDE58XDIAqC7j0yIbpjNHBz4'  
sheet = client.open_by_key(SHEET_ID)

worksheet = sheet.sheet1 

root = tk.Tk()
root.withdraw()  # Hide main window
task_done = simpledialog.askstring("Task Input", "Enter today's task:")

if task_done:  # Only update if user inputs a task
    start_time = "9:30:00"  # Default start time
    end_time = "18:30:00"   # Default end time
    total_time = "9:00:00"  # Default total time

    today_date = datetime.today().strftime('%d %b').upper() 
    # Prepare row data
    new_row = [today_date, "project_name(default)", task_done, start_time, end_time, total_time]

    # Append the new row
    worksheet.append_row(new_row)

    print(f"✅ Timesheet updated for {today_date} with task: {task_done}")
else:
    print("❌ No task entered. Timesheet update canceled.")