"use client";
import React, { useEffect, useState } from "react";
import TaskItem from "./TaskItem";
import TaskForm from "./TaskForm";
import { apiFetch } from "../lib/api";
import { useAuth } from "../lib/auth";

type Task = {
  id: string;
  user_id: string;
  title: string;
  description?: string | null;
  completed: boolean;
};

export default function TaskList({ userId }: { userId: string }) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(false);
  const { userId: authUserId } = useAuth();

  useEffect(() => {
    if (!userId) return;
    fetchTasks();
  }, [userId]);

  async function fetchTasks() {
    setLoading(true);
    try {
      const res = await apiFetch(`/api/${userId}/tasks`);
      if (!res.ok) throw new Error(await res.text());
      const data = await res.json();
      setTasks(data);
    } finally {
      setLoading(false);
    }
  }

  async function handleCreate(payload: { title: string; description?: string }) {
    const res = await apiFetch(`/api/${userId}/tasks`, { method: "POST", body: JSON.stringify(payload) });
    if (!res.ok) throw new Error(await res.text());
    const created = await res.json();
    setTasks((s) => [created, ...s]);
  }

  async function handleDelete(id: string) {
    const res = await apiFetch(`/api/${userId}/tasks/${id}`, { method: "DELETE" });
    if (res.status !== 204) throw new Error(await res.text());
    setTasks((s) => s.filter((t) => t.id !== id));
  }

  async function handleToggle(id: string, completed: boolean) {
    const res = await apiFetch(`/api/${userId}/tasks/${id}/complete`, { method: "PATCH", body: JSON.stringify({ completed }) });
    if (!res.ok) throw new Error(await res.text());
    const updated = await res.json();
    setTasks((s) => s.map((t) => (t.id === updated.id ? updated : t)));
  }

  if (authUserId && authUserId !== userId) {
    return <div className="p-4 text-red-600">Authenticated user does not match route user. Please login.</div>;
  }

  return (
    <div className="space-y-4">
      <div className="p-4 bg-white rounded-md shadow">
        <TaskForm onSubmit={handleCreate} />
      </div>
      {loading ? <div>Loading…</div> : null}
      <div className="space-y-2">
        {tasks.map((t) => (
          <TaskItem key={t.id} id={t.id} title={t.title} description={t.description} completed={t.completed} onDelete={handleDelete} onToggle={handleToggle} />
        ))}
      </div>
    </div>
  );
}
