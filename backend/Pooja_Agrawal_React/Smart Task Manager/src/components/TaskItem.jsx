

function TaskItem({ task, onToggle, onDelete }) {
  // Determine badge color based on priority
  const getBadgeColor = (priority) => {
    switch (priority) {
      case 'High': return '#ffcccc'; // Light red
      case 'Medium': return '#fff4cc'; // Light yellow
      case 'Low': return '#ccffcc'; // Light green
      default: return '#eee';
    }
  };

  return (
    <li className="task-item">
      <input 
        type="checkbox" 
        checked={task.completed}
        onChange={() => onToggle(task.id)}
      />
      <span className={`task-title ${task.completed ? 'completed' : ''}`}>
        {task.title}
      </span>
      <span 
        className="priority-badge"
        style={{ backgroundColor: getBadgeColor(task.priority) }}
      >
        {task.priority}
      </span>
      <button onClick={() => onDelete(task.id)}>Delete</button>
    </li>
  );
}

export default TaskItem;