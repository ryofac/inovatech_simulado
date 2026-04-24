import { useEffect, useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import heroImg from './assets/hero.png'
import './App.css'
import axios from 'axios'


const api = axios.create({
  baseURL: "http://localhost:8000/api",
  validateStatus: () => true
})

function App() {

  const [password, setPassword] = useState("")
  const [username, setUsername] = useState("")
  const [token, setToken] = useState(localStorage.getItem("token"))

  useEffect(() => {}, [token])

  const handleLogin = async () => {
    const response = await api.post("auth/login", {email:username, password})
    if(response.status !== 200) {
      alert("Usuário ou Senha incorretos!")
      return
    }

    const {access} = response.data

    localStorage.setItem("token", access)
    setToken(access)
  }
  
  
  if (token) {
    return <h1>Login realizado com sucesso!</h1>
  }

  return <form >
    <label htmlFor=""> Email </label>
    <input type="text" onChange={(event) => {setUsername(event.target.value)}} />

      <label htmlFor=""> Senha </label>
      <input type="password" onChange={(event) => {setPassword(event.target.value)}} />
    <button type='button' onClick={() => {handleLogin()}}> Entrar</button>

  </form>
}

export default App
