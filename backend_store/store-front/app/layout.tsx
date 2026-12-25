"use client"

import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";
import Link from "next/dist/client/link";
import { redirect } from "next/dist/client/components/navigation";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});


export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html
      lang="en"
      className={`${geistSans.variable} ${geistMono.variable} h-full antialiased`}
    >
      <body className="min-h-full flex flex-col">
        <nav style={{ padding: 10, background: "#eee", display: "flex", gap: 15 }}>
          <Link href="/">المنتجات</Link>
          <Link href="/cart">السلة</Link>
          <Link href="/orders">طلباتي</Link>
          <Link href="/login">دخول</Link>
          <Link href="/register">تسجيل</Link>
          <button onClick={() => {
            localStorage.removeItem("token")
            redirect("/login")
          }}>خروج</button>
        </nav>
        {children}
      </body>
    </html>
  );
}
