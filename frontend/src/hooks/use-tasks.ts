"use client";

/**
 * Task management hooks using TanStack Query.
 */

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { api, getErrorMessage } from "@/lib/api";
import type {
  CreateTaskData,
  Task,
  TaskListResponse,
  UpdateTaskData,
} from "@/types";

const TASKS_KEY = ["tasks"];

/**
 * Fetch all tasks for current user.
 */
export function useTasks(completed?: boolean) {
  return useQuery({
    queryKey: [...TASKS_KEY, { completed }],
    queryFn: async () => {
      const params = new URLSearchParams();
      if (completed !== undefined) {
        params.append("completed", String(completed));
      }
      const response = await api.get<TaskListResponse>(
        `/tasks?${params.toString()}`
      );
      return response.data;
    },
  });
}

/**
 * Create a new task.
 */
export function useCreateTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: async (data: CreateTaskData) => {
      const response = await api.post<Task>("/tasks", data);
      return response.data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: TASKS_KEY });
    },
    onError: (error) => {
      console.error("Failed to create task:", getErrorMessage(error));
    },
  });
}

/**
 * Update an existing task.
 */
export function useUpdateTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: async ({
      id,
      data,
    }: {
      id: string;
      data: UpdateTaskData;
    }) => {
      const response = await api.put<Task>(`/tasks/${id}`, data);
      return response.data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: TASKS_KEY });
    },
    onError: (error) => {
      console.error("Failed to update task:", getErrorMessage(error));
    },
  });
}

/**
 * Toggle task completion status.
 */
export function useToggleTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: async ({ id, completed }: { id: string; completed: boolean }) => {
      const response = await api.patch<Task>(`/tasks/${id}`, { completed });
      return response.data;
    },
    // Optimistic update
    onMutate: async ({ id, completed }) => {
      await queryClient.cancelQueries({ queryKey: TASKS_KEY });

      const previousTasks = queryClient.getQueryData<TaskListResponse>(TASKS_KEY);

      if (previousTasks) {
        queryClient.setQueryData<TaskListResponse>(TASKS_KEY, {
          ...previousTasks,
          tasks: previousTasks.tasks.map((task) =>
            task.id === id ? { ...task, completed } : task
          ),
        });
      }

      return { previousTasks };
    },
    onError: (error, _, context) => {
      if (context?.previousTasks) {
        queryClient.setQueryData(TASKS_KEY, context.previousTasks);
      }
      console.error("Failed to toggle task:", getErrorMessage(error));
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: TASKS_KEY });
    },
  });
}

/**
 * Delete a task.
 */
export function useDeleteTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: async (id: string) => {
      await api.delete(`/tasks/${id}`);
      return id;
    },
    // Optimistic update
    onMutate: async (id) => {
      await queryClient.cancelQueries({ queryKey: TASKS_KEY });

      const previousTasks = queryClient.getQueryData<TaskListResponse>(TASKS_KEY);

      if (previousTasks) {
        queryClient.setQueryData<TaskListResponse>(TASKS_KEY, {
          ...previousTasks,
          tasks: previousTasks.tasks.filter((task) => task.id !== id),
          total: previousTasks.total - 1,
        });
      }

      return { previousTasks };
    },
    onError: (error, _, context) => {
      if (context?.previousTasks) {
        queryClient.setQueryData(TASKS_KEY, context.previousTasks);
      }
      console.error("Failed to delete task:", getErrorMessage(error));
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: TASKS_KEY });
    },
  });
}
