import { useState } from "react"

// useState is a HOOK — it lets components remember data!
// When state changes → React re-renders the component automatically

function TaskList() {

  // useState returns [currentValue, functionToUpdateIt]
  const [tasks, setTasks] = useState([
    { id: 1, text: "Build landing page", done: false },
    { id: 2, text: "Set up database", done: true },
    { id: 3, text: "Create API endpoints", done: false },
    { id: 4, text: "Deploy to production", done: false },
  ])

  const [newTask, setNewTask] = useState("")

  // Toggle task done/undone
  const toggleTask = (id) => {
    setTasks(tasks.map(task =>
      task.id === id ? { ...task, done: !task.done } : task
    ))
  }

  // Add new task
  const addTask = () => {
    if (!newTask.trim()) return

    const task = {
      id: Date.now(),  // unique id using timestamp
      text: newTask,
      done: false
    }

    setTasks([...tasks, task])  // spread old tasks + add new one
    setNewTask("")  // clear input
  }

  // Delete task
  const deleteTask = (id) => {
    setTasks(tasks.filter(task => task.id !== id))
  }

  // Count completed
  const completed = tasks.filter(t => t.done).length

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <h2 style={styles.title}>📋 Sprint Tasks</h2>
        <span style={styles.badge}>
          {completed}/{tasks.length} done
        </span>
      </div>

      {/* Add task input */}
      <div style={styles.inputRow}>
        <input
          style={styles.input}
          type="text"
          placeholder="Add new task..."
          value={newTask}
          onChange={(e) => setNewTask(e.target.value)}
          onKeyPress={(e) => e.key === "Enter" && addTask()}
        />
        <button style={styles.addBtn} onClick={addTask}>
          + Add
        </button>
      </div>

      {/* Task list — using map() to render each task */}
      {tasks.map(task => (
        <div key={task.id} style={styles.taskItem}>
          <input
            type="checkbox"
            checked={task.done}
            onChange={() => toggleTask(task.id)}
            style={{ cursor: "pointer", width: "18px", height: "18px" }}
          />
          <span style={{
            ...styles.taskText,
            textDecoration: task.done ? "line-through" : "none",
            color: task.done ? "#aaa" : "#333"
          }}>
            {task.text}
          </span>
          <button
            style={styles.deleteBtn}
            onClick={() => deleteTask(task.id)}
          >
            🗑️
          </button>
        </div>
      ))}

      {tasks.length === 0 && (
        <p style={{ textAlign: "center", color: "#aaa", padding: "20px" }}>
          No tasks! Add one above ☝️
        </p>
      )}
    </div>
  )
}

const styles = {
  container: {
    backgroundColor: "white",
    padding: "25px",
    borderRadius: "12px",
    boxShadow: "0 4px 15px rgba(0,0,0,0.08)",
  },
  header: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: "20px",
  },
  title: {
    color: "#1a1a2e",
    margin: 0,
  },
  badge: {
    backgroundColor: "#e94560",
    color: "white",
    padding: "4px 14px",
    borderRadius: "20px",
    fontSize: "14px",
  },
  inputRow: {
    display: "flex",
    gap: "10px",
    marginBottom: "20px",
  },
  input: {
    flex: 1,
    padding: "10px 15px",
    border: "2px solid #eee",
    borderRadius: "8px",
    fontSize: "15px",
    outline: "none",
  },
  addBtn: {
    backgroundColor: "#1a1a2e",
    color: "white",
    border: "none",
    padding: "10px 20px",
    borderRadius: "8px",
    cursor: "pointer",
    fontSize: "15px",
  },
  taskItem: {
    display: "flex",
    alignItems: "center",
    gap: "15px",
    padding: "12px",
    borderRadius: "8px",
    marginBottom: "8px",
    backgroundColor: "#f9f9f9",
  },
  taskText: {
    flex: 1,
    fontSize: "15px",
  },
  deleteBtn: {
    background: "none",
    border: "none",
    cursor: "pointer",
    fontSize: "16px",
  }
}

export default TaskList