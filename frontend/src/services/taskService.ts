import { Task } from '../lib/types';
import { apiClient } from '../lib/api';

// Task service implementing the TaskServiceInterface
class TaskService {
  // Get all tasks for the current user
  async getAllTasks(): Promise<Task[]> {
    return await apiClient.getTasks();
  }

  // Create a new task for the current user
  async createTask(taskData: Omit<Task, 'id' | 'userId' | 'createdAt' | 'updatedAt'>): Promise<Task> {
    return await apiClient.createTask(taskData);
  }

  // Update a task for the current user
  async updateTask(id: number, taskData: Partial<Omit<Task, 'id' | 'userId'>>): Promise<Task> {
    return await apiClient.updateTask(id, taskData);
  }

  // Delete a task for the current user
  async deleteTask(id: number): Promise<void> {
    return await apiClient.deleteTask(id);
  }

  // Toggle task completion status
  async toggleTaskCompletion(id: number): Promise<Task> {
    return await apiClient.toggleTaskCompletion(id);
  }
}

export const taskService = new TaskService();