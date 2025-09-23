Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "C:\Users\VIKRANT\PycharmProjects\Selenium_Project\Git_Project_Email_Task_Scheduler"
WshShell.Run """C:\Users\VIKRANT\PycharmProjects\Selenium_Project\.venv\Scripts\activate"" && python main.py", 0, False