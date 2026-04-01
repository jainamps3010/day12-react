// Component using PROPS to display team member info
function TeamCard({ name, role, emoji, tasks, status }) {
  return (
    <div style={styles.card}>
      <div style={styles.avatar}>{emoji}</div>
      <div style={styles.info}>
        <h3 style={styles.name}>{name}</h3>
        <p style={styles.role}>{role}</p>
        <p style={styles.tasks}>🔧 {tasks} tasks this week</p>
      </div>
      <span style={{
        ...styles.status,
        backgroundColor: status === "Active" ? "#d4edda" : "#fff3cd",
        color: status === "Active" ? "#155724" : "#856404",
      }}>
        {status}
      </span>
    </div>
  )
}

const styles = {
  card: {
    backgroundColor: "white",
    padding: "20px",
    borderRadius: "12px",
    boxShadow: "0 4px 15px rgba(0,0,0,0.08)",
    display: "flex",
    alignItems: "center",
    gap: "15px",
  },
  avatar: {
    fontSize: "40px",
    backgroundColor: "#f0f0f0",
    padding: "10px",
    borderRadius: "50%",
  },
  info: { flex: 1 },
  name: {
    margin: 0,
    fontSize: "17px",
    color: "#1a1a2e",
  },
  role: {
    margin: "4px 0",
    color: "#888",
    fontSize: "14px",
  },
  tasks: {
    margin: 0,
    fontSize: "13px",
    color: "#555",
  },
  status: {
    padding: "5px 14px",
    borderRadius: "20px",
    fontSize: "13px",
    fontWeight: "bold",
  }
}

export default TeamCard