"use client"
import { useEffect, useState } from "react"

export default function Cart() {
  const [items, setItems] = useState([])
  const [message, setMessage] = useState("")

  async function getCart() {
    const token = localStorage.getItem("token")
    const res = await fetch("http://localhost:8000/cart", {
      headers: { "Authorization": `Bearer ${token}` }
    })
    const data = await res.json()
    setItems(data)
  }

  async function makeOrder() {
    const token = localStorage.getItem("token")
    const res = await fetch("http://localhost:8000/orders", {
      method: "POST",
      headers: { "Authorization": `Bearer ${token}` }
    })
    const data = await res.json()
    setMessage(JSON.stringify(data))
    getCart()  // بعد الطلب، السلة هتفضى، فبنحدثها
  }

  useEffect(() => {
    getCart()
  }, [])

  const total = items.reduce((sum, item) => sum + item.price * item.quantity, 0)

  return (
    <div style={{ padding: 20 }}>
      <h1>السلة</h1>
      {items.map((item) => (
        <div key={item.id} style={{ border: "1px solid #ccc", padding: 10, margin: 10 }}>
          <p>{item.name} - {item.price} جنيه × {item.quantity}</p>
        </div>
      ))}
      <h3>الإجمالي: {total} جنيه</h3>
      <button onClick={makeOrder}>اعمل طلب</button>
      <p>{message}</p>
    </div>
  )
}