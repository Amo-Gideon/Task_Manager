import Sidebar from "./components/Sidebar";
import TaskItem from "./components/TaskItem";
import { useEffect, useState } from "react";
import { Menu, X } from "lucide-react";
import Auth from "./components/Auth";
import {
  getTasks,
  createTask,
  updateTask,
  deleteTask as deleteTaskApi,
} from "./api/tasks";

type Task = {
  id: number;
  title: string;
  completed: boolean;
};

function App() {
  const [token, setToken] = useState<string | null>(() =>
    localStorage.getItem("access_token"),
  );
  const [activePage, setActivePage] = useState("dashboard");
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isTasksLoading, setIsTasksLoading] = useState(false);
  const [newTask, setNewTask] = useState("");
  const [taskError, setTaskError] = useState("");
  useEffect(() => {
    if (!token) return;

    async function loadTasks() {
      setIsTasksLoading(true);

      try {
        const data = await getTasks();

        setTaskError("");

        setTasks(
          data.map((task) => ({
            id: task.task_id,
            title: task.name,
            completed: task.completed,
          })),
        );
      } catch (error) {
        console.error("Failed to load tasks:", error);
        setTaskError("Could not load tasks from the server.");
      } finally {
        setIsTasksLoading(false);
      }
    }

    loadTasks();
  }, [token]);
  function handleLogout() {
    localStorage.removeItem("access_token");
    setToken(null);
  }
  // Keep this function INSIDE App

  async function toggleTask(taskId: number) {
    console.time("toggle-test");
    console.log("Toggle button clicked!");
    const task = tasks.find((task) => task.id === taskId);

    if (!task) return;

    const previousCompleted = task.completed;
    const newCompleted = !previousCompleted;

    // 1. Update the UI immediately
    setTasks((currentTasks) =>
      currentTasks.map((task) =>
        task.id === taskId ? { ...task, completed: newCompleted } : task,
      ),
    );
    console.timeEnd("toggle-test");
    setTaskError("");
    console.log("1. Before API request");
    try {
      // 2. Save the change in the backend
      await updateTask(taskId, {
        completed: newCompleted,
      });
      console.log("2. API request completed");
    } catch (error) {
      console.error("Failed to update task:", error);

      // 3. Roll back if the backend request fails
      setTasks((currentTasks) =>
        currentTasks.map((task) =>
          task.id === taskId ? { ...task, completed: previousCompleted } : task,
        ),
      );

      setTaskError("Could not update task. Please try again.");
    }
  }

  async function editTask(taskId: number, newTitle: string) {
    const trimmedTitle = newTitle.trim();

    if (!trimmedTitle) {
      setTaskError("Task title cannot be empty.");
      return;
    }

    if (trimmedTitle.length > 100) {
      setTaskError("Task title cannot exceed 100 characters.");
      return;
    }

    // Keep the original title in case the request fails.
    const previousTask = tasks.find((task) => task.id === taskId);

    if (!previousTask) return;

    // Update the UI immediately.
    setTasks((currentTasks) =>
      currentTasks.map((task) =>
        task.id === taskId ? { ...task, title: trimmedTitle } : task,
      ),
    );

    setTaskError("");

    try {
      await updateTask(taskId, {
        name: trimmedTitle,
      });
    } catch (error) {
      console.error("Failed to edit task:", error);

      // Restore the original title if saving fails.
      setTasks((currentTasks) =>
        currentTasks.map((task) =>
          task.id === taskId ? { ...task, title: previousTask.title } : task,
        ),
      );

      setTaskError("Could not update task. Please try again.");
    }
  }

  async function addTask() {
    const trimmedTask = newTask.trim();

    if (!trimmedTask) {
      setTaskError("Please enter a task.");
      return;
    }

    if (trimmedTask.length > 100) {
      setTaskError("Task title cannot exceed 100 characters.");
      return;
    }

    // Create a temporary task for immediate display.
    const temporaryId = -Date.now();

    const temporaryTask: Task = {
      id: temporaryId,
      title: trimmedTask,
      completed: false,
    };

    // Update the UI immediately.
    setTasks((currentTasks) => [...currentTasks, temporaryTask]);
    setNewTask("");
    setTaskError("");

    try {
      const response = await createTask({
        name: trimmedTask,
      });

      // Replace the temporary task with the real database task.
      const savedTask: Task = {
        id: response.task_id,
        title: response.name,
        completed: response.completed,
      };

      setTasks((currentTasks) =>
        currentTasks.map((task) =>
          task.id === temporaryId ? savedTask : task,
        ),
      );
    } catch (error) {
      console.error("Failed to create task:", error);

      // Remove the temporary task if saving failed.
      setTasks((currentTasks) =>
        currentTasks.filter((task) => task.id !== temporaryId),
      );

      setNewTask((currentValue) => currentValue || trimmedTask);
      setTaskError("Could not save your task. Please try again.");
    }
  }

  async function deleteTask(taskId: number) {
    // Keep the deleted task in case the request fails.
    const deletedTask = tasks.find((task) => task.id === taskId);

    if (!deletedTask) return;

    // Remove it from the UI immediately.
    setTasks((currentTasks) =>
      currentTasks.filter((task) => task.id !== taskId),
    );

    setTaskError("");

    try {
      await deleteTaskApi(taskId);
    } catch (error) {
      console.error("Failed to delete task:", error);

      // Restore the task if deletion fails.
      setTasks((currentTasks) => [...currentTasks, deletedTask]);

      setTaskError("Could not delete task. Please try again.");
    }
  }

  const completedCount = tasks.filter((task) => task.completed).length;
  const pendingCount = tasks.length - completedCount;
  const completionRate =
    tasks.length === 0 ? 0 : Math.round((completedCount / tasks.length) * 100);
  const visibleTasks = tasks.filter((task) => {
    if (activePage === "tasks") {
      return !task.completed;
    }

    if (activePage === "completed") {
      return task.completed;
    }

    return true;
  });
  if (!token) {
    return (
      <Auth
        onLogin={(newToken) => {
          localStorage.setItem("access_token", newToken);
          setToken(newToken);
        }}
      />
    );
  }
  return (
    <div className="flex min-h-screen bg-[#0B1220] text-white">
      {isMobileMenuOpen && (
        <div
          onClick={() => setIsMobileMenuOpen(false)}
          className="fixed inset-0 z-40 bg-black/60 md:hidden"
        />
      )}
      <Sidebar
        activePage={activePage}
        onNavigate={(page) => {
          setActivePage(page);
          setIsMobileMenuOpen(false);
        }}
        isMobileMenuOpen={isMobileMenuOpen}
      />

      <main className="min-w-0 flex-1 p-4 md:p-8">
        <button
          onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
          className="mb-6 rounded-lg bg-slate-800 p-2 text-white md:hidden"
          aria-label={isMobileMenuOpen ? "Close menu" : "Open menu"}
        >
          {isMobileMenuOpen ? <X size={24} /> : <Menu size={24} />}
        </button>
        <header className="mb-8">
          <h1 className="text-3xl font-bold">
            {activePage === "dashboard"
              ? "Dashboard"
              : activePage === "tasks"
                ? "My Tasks"
                : "Completed Tasks"}
          </h1>

          <p className="mt-2 text-slate-400">
            {activePage === "dashboard"
              ? "Welcome back! Here's your task overview."
              : activePage === "tasks"
                ? "Manage your pending tasks."
                : "Review the tasks you have completed."}
          </p>
          <button
            onClick={handleLogout}
            className="mt-4 rounded-lg bg-red-500/10 px-4 py-2 text-sm text-red-400 hover:bg-red-500/20"
          >
            Logout
          </button>
        </header>
        {activePage === "dashboard" && (
          <section>
            <h2 className="mb-5 text-xl font-semibold">Overview</h2>

            <div className="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
              <div className="rounded-xl bg-slate-800 p-6">
                <p className="text-sm text-slate-400">Total Tasks</p>
                <h3 className="mt-2 text-3xl font-bold">{tasks.length}</h3>
              </div>

              <div className="rounded-xl bg-slate-800 p-6">
                <p className="text-sm text-slate-400">Completed</p>
                <h3 className="mt-2 text-3xl font-bold text-green-400">
                  {completedCount}
                </h3>
              </div>

              <div className="rounded-xl bg-slate-800 p-6">
                <p className="text-sm text-slate-400">Pending</p>
                <h3 className="mt-2 text-3xl font-bold text-purple-400">
                  {pendingCount}
                </h3>
              </div>
            </div>
            <div className="mt-6 rounded-xl bg-slate-800 p-6">
              <div className="mb-3 flex items-center justify-between">
                <p className="font-medium">Overall Progress</p>
                <p className="text-sm text-purple-400">{completionRate}%</p>
              </div>

              <div className="h-3 overflow-hidden rounded-full bg-slate-700">
                <div
                  className="h-full rounded-full bg-purple-500 transition-all duration-500"
                  style={{ width: `${completionRate}%` }}
                />
              </div>
            </div>
          </section>
        )}

        <section className="mt-10">
          <h2 className="mb-5 text-xl font-semibold">
            {activePage === "dashboard"
              ? `Recent Tasks (${tasks.length})`
              : activePage === "tasks"
                ? `Pending Tasks (${visibleTasks.length})`
                : `Completed Tasks (${visibleTasks.length})`}
          </h2>
          <div className="mb-5 flex gap-3">
            <input
              type="text"
              placeholder="Enter a new task..."
              value={newTask}
              onChange={(event) => {
                setNewTask(event.target.value);
                setTaskError("");
              }}
              onKeyDown={(event) => {
                if (event.key === "Enter") {
                  addTask();
                }
              }}
              className="flex-1 rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white outline-none focus:border-purple-500"
            />
            {taskError && (
              <p className="mt-2 text-sm text-red-400">{taskError}</p>
            )}

            <button
              onClick={addTask}
              className="rounded-lg bg-purple-600 px-5 py-3 font-medium hover:bg-purple-500"
            >
              Add Task
            </button>
          </div>
          <div className="rounded-xl bg-slate-800 px-6">
            {isTasksLoading ? (
              <p className="py-6 text-center text-slate-400">
                Loading your tasks...
              </p>
            ) : visibleTasks.length === 0 ? (
              <p className="py-6 text-center text-slate-400">
                No tasks to display.
              </p>
            ) : (
              visibleTasks.map((task) => (
                <TaskItem
                  key={task.id}
                  title={task.title}
                  completed={task.completed}
                  onToggle={() => toggleTask(task.id)}
                  onDelete={() => {
                    if (task.id < 0) return;
                    deleteTask(task.id);
                  }}
                  onEdit={(newTitle) => editTask(task.id, newTitle)}
                />
              ))
            )}
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
