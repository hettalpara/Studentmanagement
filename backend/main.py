import os
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
import psycopg2
from dotenv import load_dotenv
from pydantic import BaseModel  

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allows all headers
)

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is not set")

class Student(BaseModel):
    id: int
    name: str
    course: str

#get all students
@app.get('/students')
def get_all_students():
    connection = psycopg2.connect(DATABASE_URL)
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    print(rows)              #[(1, 'John', 'Doe', 20), (2, 'Jane', 'Smith', 22)]
    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2],
        })
    cursor.close()
    connection.close()
    return result

@app.get('/students/{id}')
def get_single_student(id):
    try:
        connection = psycopg2.connect(DATABASE_URL)
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM students WHERE id = %s', (id,))
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return {
            'id': row[0],
            'name': row[1],
            'course': row[2],
        }
    except:
       raise Exception('Student not found')

#create student record
@app.post('/students')

def create_student_record(student: Student):
    try:
        connection = psycopg2.connect(DATABASE_URL)
        cursor = connection.cursor()
        cursor.execute('INSERT INTO students (id, name, course) VALUES (%s, %s, %s)',(student.id, student.name, student.course), )
        connection.commit()
        cursor.close()
        connection.close()
        raise HTTPException(status_code=201, detail='Student record successfully created!')
    
    except psycopg2.IntegrityError:
      connection.rollback()
      cursor.close()
      raise HTTPException(status_code=400, detail='ID already exists!')

#Update student record
@app.put('/students/{id}')
def update_student_record(id: int, student: Student):
    connection = psycopg2.connect(DATABASE_URL)
    cursor = connection.cursor()
    try:
        cursor.execute('UPDATE students SET id = %s, name = %s, course = %s WHERE id = %s', (student.id, student.name, student.course, id),)
        if (cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code=404, detail='Invalid ID!')
        connection.commit()
        cursor.close()
    except psycopg2.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400, detail='ID already exists!')

#partial update
@app.patch('/students/{id}')
def partial_update(id: int, student: Student):
    connection = psycopg2.connect(DATABASE_URL)
    cursor = connection.cursor()
    if(student.id != None):
        cursor.execute('UPDATE students SET id = %s WHERE id = %s', (student.id, id),)
    if(student.name != None):
        cursor.execute('UPDATE students SET name = %s WHERE id = %s', (student.name, id),)
    if(student.course != None):
        cursor.execute('UPDATE students SET course = %s WHERE id = %s', (student.course, id),)
    if (cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code=404, detail='Invalid ID!')
    connection.commit()
    cursor.close()
    raise HTTPException(status_code=200, detail='Record Partially Updated')

#Delete student record
@app.delete('/students/{id}')
def delete_record(id: int):
    connection = psycopg2.connect(DATABASE_URL)
    cursor = connection.cursor()
    cursor.execute('DELETE FROM students WHERE id = %s', (id,),)
    connection.commit()
    if (cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code=404, detail='Invalid ID')
    cursor.close()
    raise HTTPException(status_code=200, detail='Record Deleted Successfully')
