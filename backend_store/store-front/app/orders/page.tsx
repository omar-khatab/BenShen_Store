"use client"
import { useEffect, useState } from "react"

export default function Orders() {
  const [orders, setOrders] = useState([])

  async function getOrders() {
    const token = localStorage.getItem("token")
    const res = await fetch("http://localhost:8000/orders", {
      headers: { "Authorization": `Bearer ${token}` }
    })
    const data = await res.json()
    setOrders(data)
  }

  useEffect(() => {
    getOrders()
  }, [])

  return (
    <div style={{ padding: 20 }}>
      <h1>طلباتي</h1>
      {orders.map((order) => (
        <div key={order.id} style={{ border: "1px solid #ccc", padding: 10, margin: 10 }}>
          <p>طلب رقم {order.id} - {order.total} جنيه - {order.status}</p>
          {order.items.map((item, i) => (
            <p key={i}>{item.name} × {item.quantity} = {item.price * item.quantity} جنيه</p>
          ))}
        </div>
      ))}
    </div>
  )
}