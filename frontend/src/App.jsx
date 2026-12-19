import { useEffect, useState } from 'react'
import axios from 'axios'
import './app.css'

function App() {

  const [students, setStudents] = useState([])
  const [id, setId] = useState('')
  const [name, setName] = useState('')
  const [course, setCourse] = useState('')
  const [isEdit, setIsEdit]=useState(false)
  const [editId, setEditId]=useState('')
  const BASE_URL = 'http://127.0.0.1:8000'
  console.log(id, name, course)
  async function fetchAllStudents() {
    const response = await axios.get(`${BASE_URL}/students`)
    const result = response.data
    setStudents(result)  
  }

  //useEffect(function, array)
  useEffect(() => {
    fetchAllStudents()  
  } , [])
  
  function saveId(Event) {
    setId(Event.target.value)
  }
  function saveName(Event) {
    setName(Event.target.value)
  }
  function saveCourse(Event) {
    setCourse(Event.target.value)
  }

  async function SubmitFrom(event){
    event.preventDefault()
    if(isEdit){
      const response = await axios.put(`${BASE_URL}/students/${editId}`, {id:id, name:name, course:course})
      window.alert(response.data?.detail || 'Record Updated Successfully')
      await fetchAllStudents()
    }else{
      const response = await axios.post(`${BASE_URL}/students`, {id:id, name:name, course:course})
      window.alert(response.data.detail)
      await fetchAllStudents() 
    }
  }
  async function EditData(s){
    setEditId(s.id)
    setId(s.id)
    setName(s.name)
    setCourse(s.course)
    setIsEdit(true)
  }
  async function DeleteData(id){
    console.log(id)
    const response = await axios.delete(`${BASE_URL}/students/${id}`, {id:id, name:name, course:course})
    fetchAllStudents()
    window.alert(response.data.detail)
  }

  return (
    <div className='container'>
      <h1>Student Management System</h1>
      <form className='student-form' onSubmit={SubmitFrom}>
        <input type="number" placeholder="ID" onChange={saveId} value={id}/>
        <input type="text" placeholder="Name" onChange={saveName} value={name}/>
        <input type="text" placeholder="Course" onChange={saveCourse} value={course}/> 
        <button type="submit">{isEdit==true ? 'update' : 'submit'}</button>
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
          {students.map((s) => {
            return (
              <tr key={s.id}>
                <td>{s.id}</td>
                <td>{s.name}</td>
                <td>{s.course}</td>
                <td><button type="button" className='edit-btn' onClick={ ()=>{EditData(s)} }>Edit</button></td>
                <td><button type="button" className='delete-btn' onClick={ ()=>{DeleteData(s.id)} }>Delete</button></td>
              </tr>
            )
          }) }
        </tbody>
      </table>
      </div>
  );
}

export default App

