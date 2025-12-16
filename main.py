from js import document
from pyscript import display

def read_more(event):
    document.getElementById("readmore").innerHTML = "" #clears past info, making it not stack up

    # read more for OBMC Fairview
    info = {
        "campus": "OBMC Fairview",
        "description": "Our Fairview Campus in Quezon City delivers quality Montessori education to its thriving community of young families.",
        "landline": "+632 8461 7773 to 74",
        "mobile": "+63 909 560 4067, +63 999 952 2104, +63 999 952 2102",
        "email": "admissions_fv@obmontessori.edu.ph",
        "address": "Napoli Street, Neapolitan IV, Brittany Subdivision, Fairview, Quezon City"
    }

    # displaying campus details 

    display(f"Campus: {info['campus']}", target="readmore")
    display(f"Description: {info['description']}", target="readmore")
    display(f"Landline: {info['landline']}", target="readmore")
    display(f"Mobile: {info['mobile']}", target="readmore")
    display(f"Email: {info['email']}", target="readmore")
    display(f"Address: {info['address']}", target="readmore")