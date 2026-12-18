import { useEffect, useState } from 'react'
import axios from 'axios'
import './app.css'

function App() {

  const [students, setStudents] = useState([])
  
  
  async function fetchAllStudents() {
    const response = await axios.get('http://127.0.0.1:8000/students')
    const result = response.data
    setStudents(result)  
  }

  //useEffect(function, array)
  useEffect(() => {
    fetchAllStudents()  

  } , [])

  return (
    <div className='container'>
      <h1>Student Management System</h1>
      <form className='student-form'>
        <input type="number" placeholder="ID" />
        <input type="text" placeholder="Name" />
        <input type="text" placeholder="Course" />
        <button >Submit</button>
      </form>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Course</th>
            <th>Edit</th>
            <th>Delete</th>
          </tr>
        </thead>
        <tbody>
          
        </tbody>
      </table>
      </div>
  );
}

export default App

