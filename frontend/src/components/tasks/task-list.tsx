"use client";

import { useTasks } from "@/hooks/use-tasks";
import { TaskItem } from "./task-item";
import { Loading } from "@/components/ui/loading";

export function TaskList() {
  const { data, isLoading, error } = useTasks();

  if (isLoading) {
    return (
      <div className="py-8">
        <Loading />
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-4 bg-red-50 border border-red-200 rounded-lg text-red-600">
        Failed to load tasks. Please try again.
      </div>
    );
  }

  if (!data || data.tasks.length === 0) {
    return (
      <div className="py-12 text-center">
        <svg
          className="mx-auto h-12 w-12 text-gray-400"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={1.5}
            d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
          />
        </svg>
        <h3 className="mt-2 text-sm font-medium text-gray-900">No tasks yet</h3>
        <p className="mt-1 text-sm text-gray-500">
          Create your first task to get started!
        </p>
      </div>
    );
  }

  const completedCount = data.tasks.filter((t) => t.completed).length;
  const pendingCount = data.tasks.length - completedCount;

  return (
    <div className="space-y-4">
      {/* Summary */}
      <div className="flex justify-between text-sm text-gray-600">
        <span>Total: {data.total} tasks</span>
        <span>
          Completed: {completedCount} | Pending: {pendingCount}
        </span>
      </div>

      {/* Task items */}
      <div className="space-y-2">
        {data.tasks.map((task) => (
          <TaskItem key={task.id} task={task} />
        ))}
      </div>
    </div>
  );
}
