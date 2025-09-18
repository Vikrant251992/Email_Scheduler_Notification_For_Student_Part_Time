@echo off
echo Starting script at %date% %time% > run_log.txt 2>&1
cd C:\Users\VIKRANT\PycharmProjects\Selenium_Project\Git_Project_Email_Task_Scheduler >> run_log.txt 2>&1
call C:\Users\VIKRANT\PycharmProjects\Selenium_Project\.venv\Scripts\activate >> run_log.txt 2>&1
if errorlevel 1 (
    echo Activation failed at %date% %time% >> run_log.txt 2>&1
    pause
    exit /b 1
)
echo Activating virtual environment >> run_log.txt 2>&1
python main.py >> run_log.txt 2>&1
if errorlevel 1 (
    echo Python execution failed at %date% %time% >> run_log.txt 2>&1
    pause
    exit /b 1
)
echo Script finished at %date% %time% >> run_log.txt 2>&1
pause