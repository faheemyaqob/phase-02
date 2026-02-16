import "../styles/globals.css";
import React from "react";
import AuthProvider from "../lib/auth";

export const metadata = {
  title: "Evolution of Todo",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <AuthProvider>
          <main className="min-h-screen bg-gray-50">{children}</main>
        </AuthProvider>
      </body>
    </html>
  );
}
