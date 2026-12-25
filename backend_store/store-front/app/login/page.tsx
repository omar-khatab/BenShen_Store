"use client"
import { useState } from "react"

export default function Login() {
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [message, setMessage] = useState("")

  async function handleLogin() {
    const res = await fetch("http://localhost:8000/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password })
    })
    const data = await res.json()

    if (data.token) {
      // دي أهم سطر: بنحفظ التوكن في المتصفح
      localStorage.setItem("token", data.token)
      setMessage("دخلت صح، التوكن اتحفظ")
    } else {
      setMessage(data.message)
    }
  }

  return (
    <div style={{ padding: 20 }}>
      <h1>تسجيل دخول</h1>
      <input placeholder="الايميل" onChange={(e) => setEmail(e.target.value)} /><br />
      <input placeholder="الباسورد" type="password" onChange={(e) => setPassword(e.target.value)} /><br />
      <button onClick={handleLogin}>ادخل</button>
      <p>{message}</p>
    </div>
  )
}