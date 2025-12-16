from pyscript import display
from js import document

# Club Details - dictionary
clubs = {            #id for identifying clubs
    "Marching Band": {
        "description": "For students who love playing instruments!",
        "schedule": "Tuesday and Wednesday 03:00-4:30 PM",
        "adviser": "Mr. Emilio Alumno",
        "venue": "Band Room"
    },
    "Glee Club": {
        "description": "Exercise and improve your voice by singing for your school!",
        "schedule": "Monday 03:00- 05:00 PM",
        "adviser": "Mr. Denver Martin",
        "venue": "High School Music Room"
    },
    "Dance Club": {
        "description": "Do you like moving even just a little bit? Join Dance Club!",
        "schedule": "Tuesday 03:00 - 05:00 PM",
        "adviser": "Mr. Alfred Cases",
        "venue": "Theathro Preciosa"
    },
    "Math Club": {
        "description": "Focused on math activities and competitions.",
        "schedule": "Monday 02:00 - 3:00PM",
        "adviser": "Mr. Nicole Gabuya",
        "venue": "Room 404",
        "number of members": "20",
        "category": "Academic"
    },
    "Science Club": {
        "description": "Club that focuses on experiments and theories.",
        "schedule": "Tuesday 03:00 - 04:00 PM",
        "adviser": "Ms. Jameelyn Maramag",
        "venue": "Room 404",
        "number of members": "17",
        "category": "Academic"
    },

    "Communications Arts Club": {
         "description": "Are you Artistic and creative? Then join the Arts Club!",
         "schedule": "Wednesday 03:00 - 04:00 PM, Friday 03:00 - 04:00 PM",
         "adviser": "Ms. Yannis Fernandez",
         "venue": "Room 406",
         "number of members": "20",
        "category": "Academic"
    },

    "COCC": {
         "description": "For those who desire to be future leaders,this club is for you!",
          "schedule": "Wednesday 02:30 - 04:30 PM",
          "adviser": "SSgt. Jemima David PA (Res)",
          "venue": "Quadrangle / Teatro Preciosa",
          "number of members": "25",
          "category": "Academic"
     },

     "Social Science Club": {
          "description": "Club for people who are interested in Social Sciences",
          "schedule": "Tuesday 03:00 - 04:00 PM",
          "adviser": "Mr. Roberto Lim",
          "venue": "Room 409"
       },

    "Volleyball Varsity": {
          "description": "Enhance your skills py joining the Volleyball Varsity! Play for the fun not for the win!",
          "schedule": "Wednesday 03:00 - 04:00 PM",
          "adviser": "Mr. Adrian Ruiz",
          "venue": "Quadrangle",
          "number of members": "20",
          "category": "Sports"
      },

   "Basketball Varsity": {
          "description": "For those who desire to play with balls, this one is for you!",
          "schedule": "Monday 03:00 - 04:00 PM",
          "adviser": "Mr. Adrian Ruiz",
          "venue": "Quadrangle",
          "number of members": "20",
          "category": "Sports"
      } }

def submit_club(event):     #to be able to show details of club
    choosen_club = document.getElementById("clubs").value
    document.getElementById("result").innerHTML = "" #this part is needed so that the details won't stack up

    if choosen_club == "Choose":   #this specifies the club you are choosing
        display("Please select a club.", target="result")
    else:
        info = clubs[choosen_club]

    # displaying club details
    display(f"Club Name: {choosen_club}", target="result")
    display(f"Description: {info['description']}", target="result")
    display(f"Schedule: {info['schedule']}", target="result")
    display(f"Adviser: {info['adviser']}", target="result")
    display(f"Venue: {info['venue']}", target="result")