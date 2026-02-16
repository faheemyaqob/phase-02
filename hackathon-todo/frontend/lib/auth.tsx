"use client";
import React, { createContext, useState, useContext, useEffect } from "react";

type AuthContextType = {
  token: string | null;
  userId: string | null;
  setToken: (t: string | null) => void;
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export default function AuthProvider({ children }: { children: React.ReactNode }) {
  const [token, setTokenState] = useState<string | null>(null);
  const [userId, setUserId] = useState<string | null>(null);

  useEffect(() => {
    const t = localStorage.getItem("jwt");
    if (t) {
      setTokenState(t);
      try {
        const payload = JSON.parse(atob(t.split('.')[1]));
        setUserId(payload.sub || null);
      } catch {
        setUserId(null);
      }
    }
  }, []);

  const setToken = (t: string | null) => {
    if (t) localStorage.setItem("jwt", t);
    else localStorage.removeItem("jwt");
    setTokenState(t);
    if (t) {
      try {
        const payload = JSON.parse(atob(t.split('.')[1]));
        setUserId(payload.sub || null);
      } catch {
        setUserId(null);
      }
    } else {
      setUserId(null);
    }
  };

  return (
    <AuthContext.Provider value={{ token, userId, setToken }}>{children}</AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}
