// This component takes PROPS — data passed from parent!
// Props are like function parameters for components

function StatCard({ title, value, emoji, color }) {
  return (
    <div style={{ ...styles.card, borderTop: `4px solid ${color}` }}>
      <div style={styles.emoji}>{emoji}</div>
      <div style={styles.value}>{value}</div>
      <div style={styles.title}>{title}</div>
    </div>
  )
}

const styles = {
  card: {
    backgroundColor: "white",
    padding: "25px",
    borderRadius: "12px",
    textAlign: "center",
    boxShadow: "0 4px 15px rgba(0,0,0,0.08)",
    flex: 1,
    minWidth: "150px",
  },
  emoji: {
    fontSize: "36px",
    marginBottom: "10px",
  },
  value: {
    fontSize: "32px",
    fontWeight: "bold",
    color: "#1a1a2e",
    marginBottom: "5px",
  },
  title: {
    fontSize: "14px",
    color: "#888",
  }
}

export default StatCard