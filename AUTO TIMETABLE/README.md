## WELCOME TO AUTO TIMETABLE

This tool is designed to automate the timetable making process for those who are productive but often indecisive about how to arrange their schedules. 

#### TO ACTIVATE THE SERVICE, PLEASE FOLLOW THESE STEPS:

1. In your terminal, create a virtual environment: 
`python -m venv venv`

2. Activate the environment:
- On Windows:
`venv\Scripts\activate`
- On macOS/Linux:
`source venv/bin/activate`

3. Install the required dependencies:
`pip install -r requirements.txt`

4. Run the application:
`python app.py`

5. Go to https://developers.google.com/workspace/calendar/api/quickstart/python and follow Python quickstart steps to ENABLE THE API, CONFIGURE OAUTH CONSENT SCREEN & AUTHORIZE CREDENTIALS FOR A DESKTOP APPLICATION

6. Save the downloaded JSON file as credentials.json, and move the file to the directory /google_calendar_interface

7. In the file google_calendar_interface/quickstart.py, please set the UTC_OFFSET according to your country.

8. Check your google calendar after picking your schedule