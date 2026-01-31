'use client';

import { useState, useEffect } from 'react'
import { useAuth } from '@/hooks/useAuth'
import { taskService } from '@/services/taskService'
import { Task } from '@/lib/types'
import TaskList from '@/components/tasks/TaskList'
import TaskForm from '@/components/tasks/TaskForm'
import TaskFilter from '@/components/tasks/TaskFilter'
import ProtectedRoute from '@/components/layout/ProtectedRoute'
import AppHeader from '@/components/layout/AppHeader'

export default function TasksPage() {
  const { user } = useAuth();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [filteredTasks, setFilteredTasks] = useState<Task[]>([]);
  const [filter, setFilter] = useState<'all' | 'active' | 'completed'>('all');
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);

  // Load tasks when component mounts
  useEffect(() => {
    loadTasks();
  }, []);

  // Apply filter when tasks or filter changes
  useEffect(() => {
    applyFilter();
  }, [tasks, filter]);

  const loadTasks = async () => {
    if (!user) return;

    try {
      setLoading(true);
      const userTasks = await taskService.getAllTasks();
      setTasks(userTasks);
    } catch (error) {
      console.error('Error loading tasks:', error);
    } finally {
      setLoading(false);
    }
  };

  const applyFilter = () => {
    let result = [...tasks];

    if (filter === 'active') {
      result = result.filter(task => !task.completed);
    } else if (filter === 'completed') {
      result = result.filter(task => task.completed);
    }

    setFilteredTasks(result);
  };

  const handleAddTask = async (taskData: Omit<Task, 'id' | 'userId' | 'createdAt' | 'updatedAt' | 'completed'>) => {
    if (!user) return;

    try {
      const newTask = await taskService.createTask({
        ...taskData,
        completed: false
      });
      setTasks([...tasks, newTask]);
      setShowForm(false);
    } catch (error) {
      console.error('Error creating task:', error);
    }
  };

  const handleToggleCompletion = async (taskId: number) => {
    try {
      const updatedTask = await taskService.toggleTaskCompletion(taskId);
      setTasks(tasks.map(task =>
        task.id === taskId ? updatedTask : task
      ));
    } catch (error) {
      console.error('Error toggling task completion:', error);
    }
  };

  const handleDeleteTask = async (taskId: number) => {
    try {
      await taskService.deleteTask(taskId);
      setTasks(tasks.filter(task => task.id !== taskId));
    } catch (error) {
      console.error('Error deleting task:', error);
    }
  };

  const handleUpdateTask = async (taskId: number, title: string, description: string) => {
    try {
      const updatedTask = await taskService.updateTask(taskId, { title, description });
      setTasks(tasks.map(task =>
        task.id === taskId ? updatedTask : task
      ));
    } catch (error) {
      console.error('Error updating task:', error);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-10 w-10 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gray-50">
        <AppHeader />
        <div className="py-8">
          <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="bg-white shadow overflow-hidden sm:rounded-lg">
              <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
                <div className="flex justify-between items-center">
                  <h2 className="text-xl font-semibold text-gray-800">My Tasks</h2>
                  <button
                    onClick={() => setShowForm(!showForm)}
                    className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
                  >
                    {showForm ? 'Cancel' : '+ Add Task'}
                  </button>
                </div>

                {showForm && (
                  <div className="mt-4">
                    <TaskForm onSubmit={handleAddTask} onCancel={() => setShowForm(false)} />
                  </div>
                )}
              </div>

              <div className="px-4 py-5 sm:p-6">
                <TaskFilter onFilterChange={setFilter} />

                <div className="mt-4">
                  <TaskList
                    tasks={filteredTasks}
                    onToggleCompletion={handleToggleCompletion}
                    onDelete={handleDeleteTask}
                    onUpdate={handleUpdateTask}
                  />
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
}