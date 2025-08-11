import datetime
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/calendar"]
UTC_OFFSET = '+08:00'


def export(timetable, first_date):
  """Shows basic usage of the Google Calendar API.
  Prints the start and name of the next 10 events on the user's calendar.
  """
  dates = get_dates(first_date)
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "google_calendar_interface/credentials.json", SCOPES
      )
      creds = flow.run_local_server(port=0)
    # Save the credentials for the next run
    with open("token.json", "w") as token:
      token.write(creds.to_json())

  try:
    service = build("calendar", "v3", credentials=creds)
    events = []
    for schedule in timetable:
      events.append(
        {
          'summary' : schedule[0],
          'start' : {'dateTime' : f"{dates[int(schedule[1])]}T{schedule[2].strftime('%H')}:{schedule[2].strftime('%M')}:00{UTC_OFFSET}"},
          'end' : {'dateTime' : f"{dates[int(schedule[1])]}T{schedule[3].strftime('%H')}:{schedule[3].strftime('%M')}:00{UTC_OFFSET}"}
        }
      )
    # int(entry[2].strftime('%H')) + (int(entry[2].strftime('%M')) / 60)
    # events = [
    #   {'summary': 'A', 'start': {'dateTime': '2025-07-07T02:15:00+08:00'}, 'end': {'dateTime': '2025-07-07T03:15:00+08:00'}}
    # ]

    print("\n\n\n\n\n\n\n\n\n")
    for event in events:
        print(event)
        service.events().insert(calendarId='primary', body=event).execute()

  except HttpError as error:
    print("Why the fuck is this triggered")
    print(f"An error occurred: {error}")


def get_dates(first_date):
  print(f"The first date is {first_date}")
  dates = []
  day_one = datetime.datetime(first_date[0], first_date[1], first_date[2])
  for i in range(7):
    current_day = day_one + datetime.timedelta(days=i)
    print(f"The current day is {current_day}")
    dates.append(current_day.strftime('%Y-%m-%d'))
  print(f"Full dates list is {dates}")
  return dates