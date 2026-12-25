"use client"
import { useState } from "react"

export default function Register() {
  const [name, setName] = useState("")
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [message, setMessage] = useState("")

  async function handleRegister() {
    const res = await fetch("http://localhost:8000/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, email, password })
    })
    const data = await res.json()
    setMessage(JSON.stringify(data))
  }

  return (
    <div style={{ padding: 20 }}>
      <h1>تسجيل جديد</h1>
      <input placeholder="الاسم" onChange={(e) => setName(e.target.value)} /><br />
      <input placeholder="الايميل" onChange={(e) => setEmail(e.target.value)} /><br />
      <input placeholder="الباسورد" type="password" onChange={(e) => setPassword(e.target.value)} /><br />
      <button onClick={handleRegister}>سجل</button>
      <p>{message}</p>
    </div>
  )
}