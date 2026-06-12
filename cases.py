import random

def get_cases():
    cases = [

        {
            "crime": "AI Model Theft from Research Lab",
            "suspects": [
                {"name": "Arjun", "alibi": "Debugging neural network", "clue": "Logged into server during breach"},
                {"name": "Riya", "alibi": "Library study session", "clue": "Access card used near lab"},
                {"name": "Dev", "alibi": "Outside on call", "clue": "Network ping matches crime time"}
            ]
        },

        {
            "crime": "Student Database Leak Incident",
            "suspects": [
                {"name": "Aman", "alibi": "Frontend development", "clue": "SQL logs show his ID access"},
                {"name": "Neha", "alibi": "Seminar hall", "clue": "Camera offline during entry"},
                {"name": "Kabir", "alibi": "Coffee break", "clue": "Admin panel accessed via session"}
            ]
        },

        {
            "crime": "Stolen Exam Paper Leak",
            "suspects": [
                {"name": "Vikram", "alibi": "Sleeping in hostel", "clue": "Phone active near staff room"},
                {"name": "Isha", "alibi": "Library study", "clue": "Printer logs match her ID"},
                {"name": "Rohan", "alibi": "Cricket ground", "clue": "Seen near faculty office"}
            ]
        },

        {
            "crime": "Missing College Server Files",
            "suspects": [
                {"name": "Sameer", "alibi": "Coding in lab", "clue": "USB activity linked to his port"},
                {"name": "Pooja", "alibi": "Cafeteria", "clue": "Server dashboard login detected"},
                {"name": "Harsh", "alibi": "Gym", "clue": "WiFi connected near server room"}
            ]
        },

        {
            "crime": "Hacked Attendance System",
            "suspects": [
                {"name": "Aakash", "alibi": "Online class", "clue": "Admin login traced to his IP"},
                {"name": "Sneha", "alibi": "Hostel room", "clue": "System accessed during her login"},
                {"name": "Yash", "alibi": "Gaming", "clue": "Backend API misuse detected"}
            ]
        },

        {
            "crime": "Broken Lab Equipment Mystery",
            "suspects": [
                {"name": "Rohit", "alibi": "Robotics work", "clue": "Fingerprint on equipment"},
                {"name": "Meera", "alibi": "Library", "clue": "Camera shows her near lab"},
                {"name": "Kunal", "alibi": "Tea break", "clue": "Tools found in his bag"}
            ]
        },

        {
            "crime": "Stolen Hackathon Code",
            "suspects": [
                {"name": "Aditya", "alibi": "UI coding", "clue": "Git commit at theft time"},
                {"name": "Simran", "alibi": "Slides work", "clue": "Repo access via her account"},
                {"name": "Nikhil", "alibi": "Food break", "clue": "USB contains stolen files"}
            ]
        },

        {
            "crime": "WiFi Network Breach",
            "suspects": [
                {"name": "Tanya", "alibi": "Lectures", "clue": "MAC address in router logs"},
                {"name": "Arnav", "alibi": "Sports", "clue": "Admin network connection"},
                {"name": "Divya", "alibi": "Notes study", "clue": "DNS anomaly from her login"}
            ]
        },

        {
            "crime": "Lost AI Dataset",
            "suspects": [
                {"name": "Krishna", "alibi": "Training model", "clue": "Dataset downloaded via his session"},
                {"name": "Ananya", "alibi": "Library", "clue": "External drive used near system"},
                {"name": "Siddharth", "alibi": "Debugging", "clue": "Cloud sync triggered from his ID"}
            ]
        },

        {
            "crime": "College Server Crash Mystery",
            "suspects": [
                {"name": "Manav", "alibi": "Uploading assignment", "clue": "High CPU usage from his script"},
                {"name": "Ishita", "alibi": "Online class", "clue": "Login during crash window"},
                {"name": "Raghav", "alibi": "Tutorial watching", "clue": "Root access logs show token use"}
            ]
        }

    ]

    return random.choice(cases)