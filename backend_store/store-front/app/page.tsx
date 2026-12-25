"use client"
import { useEffect, useState } from "react"

async function addToCart(productId) {
  const token = localStorage.getItem("token")
  const res = await fetch(`http://localhost:8000/cart?product_id=${productId}&quantity=1`, {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${token}`
    }
  })
  const data = await res.json()
  alert(JSON.stringify(data))
}

export default function Home() {
  const [products, setProducts] = useState([])
  const [search, setSearch] = useState("")

  // دي الدالة اللي بتنده الباك اند وتجيب المنتجات
  async function getProducts() {
    const res = await fetch(`http://localhost:8000/products?search=${search}`)
    const data = await res.json()
    setProducts(data)
  }

  // أول ما الصفحة تفتح، هات المنتجات
  useEffect(() => {
    getProducts()
  }, [])

  return (
    <div style={{ padding: 20 }}>
      <h1>المنتجات</h1>

      <input
        placeholder="ابحث عن منتج"
        value={search}
        onChange={(e) => setSearch(e.target.value)}
      />
      <button onClick={getProducts}>ابحث</button>

      {products.map((p) => (
        <div key={p.id} style={{ border: "1px solid #ccc", padding: 10, margin: 10 }}>
          <h3>{p.name}</h3>
          <p>{p.price} جنيه</p>
          <button onClick={() => addToCart(p.id)}>أضف للسلة</button>
        </div>
      ))}
    </div>
  )
}