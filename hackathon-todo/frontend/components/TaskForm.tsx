"use client";
import React, { useState } from "react";

type Props = {
  onSubmit: (data: { title: string; description?: string }) => Promise<void>;
  initial?: { title?: string; description?: string };
};

export default function TaskForm({ onSubmit, initial }: Props) {
  const [title, setTitle] = useState(initial?.title || "");
  const [description, setDescription] = useState(initial?.description || "");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    if (!title.trim()) return setError("Title is required");
    if (title.length > 255) return setError("Title must be 255 characters or fewer");
    if (description.length > 2000) return setError("Description too long");
    setLoading(true);
    try {
      await onSubmit({ title: title.trim(), description: description.trim() || undefined });
      setTitle("");
      setDescription("");
    } catch (err: any) {
      setError(err?.message || "Failed to save");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-2">
      <div>
        <label className="block text-sm font-medium">Title</label>
        <input value={title} onChange={(e) => setTitle(e.target.value)} className="mt-1 block w-full rounded-md border-gray-200" />
      </div>
      <div>
        <label className="block text-sm font-medium">Description</label>
        <textarea value={description} onChange={(e) => setDescription(e.target.value)} className="mt-1 block w-full rounded-md border-gray-200" />
      </div>
      {error ? <p className="text-sm text-red-600">{error}</p> : null}
      <div>
        <button disabled={loading} type="submit" className="px-4 py-2 bg-blue-600 text-white rounded-md">{loading ? 'Saving…' : 'Save'}</button>
      </div>
    </form>
  );
}
