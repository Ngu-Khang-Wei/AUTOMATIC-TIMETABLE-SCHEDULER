import dash
from dash import html, dcc, Input, Output
import webbrowser
import threading
import datetime
from google_calendar_interface.quickstart import export

class TimeTableUI:
    def __init__(self, timetables, first_date):
        '''
        Initialises all the instance variables used to generate the timetable and starts the webpage.
        '''
        app = dash.Dash(__name__)
        self.timetables = timetables
        self.current_timetable_index = 0 # To navigate between the different variations of the timetables
        self.current_timetable = None # The current timetable
        self.days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        self.day_to_column = {day: i + 2 for i, day in enumerate(self.days)}  
        self.all_time_slots = [0 + 0.25 * i for i in range(int((24) / 0.25))] + [24]
        self.rounded_time_slots = list(range(24))


        # The main timetable framework
        app.layout = html.Div([
            html.H2("Weekly Timetable", style={"textAlign" : "center", "fontFamily": "Comic Sans MS"}),
            dcc.Store(id="store-timetable", data=0),    
            html.Div(
                id = "timetable-grid",
                style={
                    "display": "grid",
                    "gridTemplateColumns": "60px repeat(7, 1fr)",
                    "gridTemplateRows": f"40px repeat(96, 15px)",
                    "width": "100%",
                    "maxWidth": "1500px",
                    "margin": "auto",
                    "border": "1px solid black",
                }
            ),
            # Buttons for going to the next or previous timetable
            html.Div([
                html.Button("Next Timetable", id="next-btn", n_clicks=0),
                html.Button("Previous Timetable", id="previous-btn", n_clicks=0)
            ], style={
                "display": "flex",
                "justifyContent": "center",
                "gap": "20px", 
                "marginTop": "20px"  
            }),

            html.Div(html.Button("Export to Google Calendar", id="gcalendar-btn", n_clicks=0))
        ])

        @app.callback(
            Input("gcalendar-btn", "n_clicks"),
            prevent_initial_call = True
        )
        def update_index(n_clicks):
            export(self.current_timetable, first_date)


        # Changes the timetable index when the next or previous buttons are clicked
        @app.callback(
            Output("store-timetable", "data"),
            [Input("next-btn", "n_clicks"), Input("previous-btn", "n_clicks")]
        )
        def update_index(n_next, n_prev):
            new_index = (n_next - n_prev) % len(self.timetables)
            self.current_timetable_index = new_index
            return new_index

        # For building the different variations of the timetables
        @app.callback(
            Output("timetable-grid", "children"),
            Input("store-timetable", "data")
        )
        def update_grid(index):
            self.current_timetable = self.timetables[index]
            corner_cell = html.Div("", style={"gridColumn": "1", "gridRow": "1", "border": "1px solid black"})
            return [corner_cell] + self.generate_day_labels() + self.generate_time_labels() + \
                self.generate_classes() + self.generate_empty_cells()

        #Automatically navigate to the webpage without needing manual intervention
        threading.Timer(1, lambda: webbrowser.open_new("http://127.0.0.1:8050/")).start()
        app.run(port=8050, debug=False, use_reloader=False)

    def generate_time_labels(self):
        '''
        Generates the time labels for the timetable (8:00 -> 20:00)
        '''

        return [
            html.Div(f"{hour}:00", style={
                "gridColumn": "1", 
                "gridRow": f"{self.all_time_slots.index(hour) + 2}/{self.all_time_slots.index(hour + 1) + 2}",  
                "border": "1px solid black",
                "fontFamily": "Comic Sans MS",
                "textAlign" : "center",
                "zIndex" : "5",
                "position" : "relative"
            
            }) for i, hour in enumerate(self.rounded_time_slots)
        ]
    

    def generate_day_labels(self):
        '''
        Generates the day labels for the timetable (Mon -> Fri)
        '''
        return [
            html.Div(day, style={
                "gridColumn": str(self.day_to_column[day]),
                "gridRow": "1",
                "border": "1px solid black",
                "fontWeight": "bold",
                "textAlign": "center",
                "padding": "5px",
                "fontFamily": "Comic Sans MS"
            }) for day in self.days
        ]
    
    def generate_classes(self):
        '''
        Generates the time labels for the timetable (8:00 -> 20:00)
        '''
        class_blocks = []
        for entry in self.current_timetable:
            # print(f"the entry is {entry}")
            # start_time = f"{entry[2].strftime('%H')}:{entry[2].strftime('%M')}"
            # end_time = f"{entry[3].strftime('%H')}:{entry[3].strftime('%M')}"
            # print(f"The end time is {int(end_time[0]) + (int(end_time[1]) / 60)}")
            # start_row = self.all_time_slots.index(int(start_time[0]) + (int(start_time[1]) / 60)) + 2
            # end_row = self.all_time_slots.index(int(end_time[0]) + (int(end_time[1]) / 60)) + 2
            start_time = int(entry[2].strftime('%H')) + (int(entry[2].strftime('%M')) / 60)
            end_time = int(entry[3].strftime('%H')) + (int(entry[3].strftime('%M')) / 60)
            # print(f"Start time is {start_time} and the end time is {end_time}")
            start_row = self.all_time_slots.index(start_time) + 2
            end_row = self.all_time_slots.index(end_time) + 2
            # print(f"The start row is {start_row} and the end row is {end_row}")
            class_blocks.append(html.Div(
                entry[0],
                style={
                    "gridColumn": str(entry[1] + 2),
                    "gridRow": f"{start_row} / {end_row}",
                    "background": "#add8e6",
                    "border" : "1px solid black",
                    "padding": "5px",
                    "textAlign": "center",
                    "fontFamily": "Comic Sans MS",
                    "fontSize" : "13px",
                }
            ))
        return class_blocks
    
    def generate_empty_cells(self):
        '''
        Generates all the class schedules
        '''
        empty_cells = []
        for hour in self.rounded_time_slots:  
            for day in self.days:  
                empty_cells.append(html.Div("", style={
                        "gridColumn": str(self.day_to_column[day]),
                        "gridRow": f"{self.all_time_slots.index(hour) + 2}/{self.all_time_slots.index(hour + 1) + 2}",  
                        "border": "1px solid black",
                        "zIndex" : "-1",
                        "position" : "relative"
                    }))
        return empty_cells