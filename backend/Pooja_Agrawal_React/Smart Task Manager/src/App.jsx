import { useState, useMemo, useEffect } from 'react';
import TaskForm from './components/TaskForm';
import TaskList from './components/TaskList';
import './App.css';

function App() {
  // --- STATE ---
  const [isDarkMode, setIsDarkMode] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [filterStatus, setFilterStatus] = useState('All');

 // --- STATE & LOCAL STORAGE ---
  // Use lazy initialization to load from localStorage directly
  const [tasks, setTasks] = useState(() => {
    const savedTasks = localStorage.getItem('smart-tasks');
    // If there are saved tasks, parse and return them. Otherwise, return an empty array.
    return savedTasks ? JSON.parse(savedTasks) : [];
  });
  // Save tasks whenever the tasks array changes
  useEffect(() => {
    localStorage.setItem('smart-tasks', JSON.stringify(tasks));
  }, [tasks]);

  // --- HANDLERS ---
  const handleAddTask = (title, priority) => {
    const newTask = {
      id: Date.now(),
      title: title,
      priority: priority,
      completed: false,
    };
    setTasks([...tasks, newTask]);
  };

  const handleToggleCompletion = (taskId) => {
    setTasks(tasks.map(task => 
      task.id === taskId ? { ...task, completed: !task.completed } : task
    ));
  };

  const handleDeleteTask = (taskId) => {
    setTasks(tasks.filter(task => task.id !== taskId));
  };

  // --- DERIVED STATE (Search & Filter) ---
  const displayedTasks = useMemo(() => {
    return tasks.filter(task => {
      // 1. Filter Check
      const matchesFilter = 
        filterStatus === 'All' ? true :
        filterStatus === 'Completed' ? task.completed :
        !task.completed;

      // 2. Search Check
      const matchesSearch = task.title.toLowerCase().includes(searchQuery.toLowerCase());

      return matchesFilter && matchesSearch;
    });
  }, [tasks, filterStatus, searchQuery]);

  // --- RENDER ---
  return (
    <div className={`app-container ${isDarkMode ? 'dark-theme' : 'light-theme'}`}>
      
      <header>
        <h2>Smart Task Manager</h2>
        <button onClick={() => setIsDarkMode(!isDarkMode)}>
          {isDarkMode ? '☀️ Light Mode' : '🌙 Dark Mode'}
        </button>
      </header>

      {/* Inputs for adding tasks */}
      <TaskForm onAddTask={handleAddTask} />

      {/* Search and Filter Controls */}
      <div className="controls-container">
        <input 
          type="text" 
          placeholder="Search tasks..." 
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
        />
        <select value={filterStatus} onChange={(e) => setFilterStatus(e.target.value)}>
          <option value="All">All Statuses</option>
          <option value="Completed">Completed</option>
          <option value="Pending">Pending</option>
        </select>
      </div>

      {/* The list of tasks */}
      <TaskList 
        tasks={displayedTasks} 
        onToggle={handleToggleCompletion} 
        onDelete={handleDeleteTask} 
      />

    </div>
  );
}

export default App;