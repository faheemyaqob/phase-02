import React from "react";
import TaskList from "../../../components/TaskList";
import { useParams } from "next/navigation";

export default function TasksPage() {
  const params = useParams();
  const userId = params?.user_id as string;

  if (!userId) return <div className="p-8">Missing user id</div>;

  return (
    <div className="p-8">
      <h2 className="text-xl font-semibold mb-4">Your Tasks</h2>
      <TaskList userId={userId} />
    </div>
  );
}
