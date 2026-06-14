from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {
        "message ": "Hello World",
    }

@app.get("/students") 
def students():
    return {
        "name":"vikas ",
        "education ": {
            "degree ": "Mca",
            "university ": "Oriental University"
        }
       }

@app.get("/course")
def course():
    return {
        "course_name ": "Python for Beginners",
        "duration ": "4 weeks",
    }

@app.get("/students/{id}/course/{course}")
def student_id(id: int ,course:str):
    return {" id" :id,
            "course":course
            }


# query parameter 
@app.get("/search")
def search(course: str):
    return {
        "course":course
    }
#  request ese bhejege  /search?course=MCA


# Multiple Query Parameters

@app.get("/searches")
def sarches(course: str, duration: str):
    return {
        "course": course,
        "duration": duration
    }
#  request ese bhejege  /search?course=MCA&duration=4weeks