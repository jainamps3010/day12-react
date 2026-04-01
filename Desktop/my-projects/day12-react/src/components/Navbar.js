function Navbar() {
  return (
    <nav style={styles.nav}>
      <div style={styles.logo}>🚀 StartupOS</div>
      <ul style={styles.links}>
        <li><a href="#" style={styles.link}>Dashboard</a></li>
        <li><a href="#" style={styles.link}>Products</a></li>
        <li><a href="#" style={styles.link}>Team</a></li>
        <li>
          <button style={styles.btn}>+ New Project</button>
        </li>
      </ul>
    </nav>
  )
}

const styles = {
  nav: {
    backgroundColor: "#1a1a2e",
    padding: "15px 40px",
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
  },
  logo: {
    color: "white",
    fontSize: "22px",
    fontWeight: "bold",
  },
  links: {
    listStyle: "none",
    display: "flex",
    gap: "25px",
    alignItems: "center",
    margin: 0,
    padding: 0,
  },
  link: {
    color: "#cccccc",
    textDecoration: "none",
    fontSize: "15px",
  },
  btn: {
    backgroundColor: "#e94560",
    color: "white",
    border: "none",
    padding: "8px 20px",
    borderRadius: "20px",
    cursor: "pointer",
    fontSize: "14px",
  }
}

export default Navbar