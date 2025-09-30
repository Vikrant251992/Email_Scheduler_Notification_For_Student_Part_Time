Welcome to the Email Task Scheduler! 📧⏰
Hi All! This little project is all about keeping mhy part-time job schedule on track. Built with Python, it’s designed to read my shift details from a simple Excel file (schedule.xlsx), send a timely email reminders and log everything along the way.
What It Does?

Reads mine Schedule: Pulls shift info (day, hours, start time) from schedule.xlsx.
Sends Reminders: Drops you an email 1 hour before your shift and a daily heads-up at a set time (customizable!).
Runs Smoothly: Uses a scheduler to keep things ticking, with logs to track what’s happening.

How to Get Started?

Clone this repo and set up a virtual environment.
Update config.ini with email details (SMTP server, sender, receiver, etc.).
Tweak schedule.xlsx with work days and times.
Run main.py or set up the included .vbs script

Fun Features:

Logs everything in automation.log for easy debugging.
Flexible timing—adjust the notification hour in schedule_reader.py.
No Task Scheduler hassles—just let the .vbs file handle it!

A Little Heads-Up:
We might see multiple emails if the script restarts (I am working on smoothing that out!).
