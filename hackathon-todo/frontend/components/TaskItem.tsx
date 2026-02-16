"use client";
import React from "react";

type Props = {
  id: string;
  title: string;
  description?: string | null;
  completed: boolean;
  onDelete: (id: string) => void;
  onToggle: (id: string, completed: boolean) => void;
};

export default function TaskItem({ id, title, description, completed, onDelete, onToggle }: Props) {
  return (
    <div className="p-4 bg-white shadow-sm rounded-md flex items-start justify-between">
      <div>
        <div className="flex items-center gap-3">
          <input type="checkbox" checked={completed} onChange={(e) => onToggle(id, e.target.checked)} />
          <h3 className={`font-medium ${completed ? 'line-through text-gray-500' : ''}`}>{title}</h3>
        </div>
        {description ? <p className="text-sm text-gray-600 mt-2">{description}</p> : null}
      </div>
      <div className="flex items-center gap-2">
        <button className="text-sm text-red-600" onClick={() => onDelete(id)}>Delete</button>
      </div>
    </div>
  );
}
