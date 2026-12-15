
import api from "./client";

export type ApiTask = {
  task_id: number;
  name: string;
  completed: boolean;
  description: string;
};

export type CreateTaskData = {
  name: string;
  description?: string;
};

export type UpdateTaskData = {
    name?: string;
    completed?: boolean;
    description?: string;
  };

// Fetch all tasks belonging to the authenticated user
export async function getTasks(): Promise<ApiTask[]> {
  const response = await api.get<ApiTask[]>("/tasks");
  return response.data;
}

// Create a new task
export async function createTask(data: CreateTaskData) {
  const response = await api.post("/tasks", data);
  return response.data;
}

// Update an existing task
export async function updateTask(
  taskId: number,
  data: UpdateTaskData,
) {
  const response = await api.patch(`/tasks/${taskId}`, data);
  return response.data;
}

// Delete a task
export async function deleteTask(taskId: number) {
  const response = await api.delete(`/tasks/${taskId}`);
  return response.data;
}
