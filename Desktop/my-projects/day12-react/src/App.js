import Navbar from "./components/Navbar"
import StatCard from "./components/StatCard"
import TaskList from "./components/TaskList"
import TeamCard from "./components/TeamCard"

function App() {

  // Data for our dashboard
  const stats = [
    { title: "Revenue",    value: "₹5L", emoji: "💰", color: "#e94560" },
    { title: "Users",      value: "1,284", emoji: "👥", color: "#1a1a2e" },
    { title: "Projects",   value: "12",    emoji: "🚀", color: "#28a745" },
    { title: "Tasks Done", value: "94%",   emoji: "✅", color: "#fd7e14" },
  ]

  const team = [
    { name: "Jainam Shah",  role: "Founder & Full Stack", emoji: "👨‍💻", tasks: 8,  status: "Active" },
    { name: "Raj Mehta",    role: "Backend Developer",    emoji: "⚙️",  tasks: 5,  status: "Active" },
    { name: "Priya Sharma", role: "UI/UX Designer",       emoji: "🎨",  tasks: 6,  status: "Active" },
    { name: "Amit Patel",   role: "DevOps Engineer",      emoji: "🔧",  tasks: 3,  status: "Away"   },
    { name: "piyushkumar shah",   role: "Founder",      emoji: "👨‍💼",  tasks: 3,  status: "Active"   },
  ]


  return (
    <div style={styles.app}>

      {/* Navbar Component */}
      <Navbar />

      {/* Main Content */}
      <div style={styles.content}>

        {/* Page Header */}
        <div style={styles.pageHeader}>
          <div>
            <h1 style={styles.pageTitle}>Good Morning, Jainam! 👋</h1>
            <p style={styles.pageSubtitle}>
              Here's what's happening with Nexcred today.
            </p>
          </div>
        </div>

        {/* Stats Row — map() through stats array */}
        <div style={styles.statsRow}>
          {stats.map((stat, index) => (
            <StatCard
              key={index}
              title={stat.title}
              value={stat.value}
              emoji={stat.emoji}
              color={stat.color}
            />
          ))}
        </div>

        {/* Middle Section */}
        <div style={styles.middleSection}>

          {/* Task List Component */}
          <div style={styles.taskSection}>
            <TaskList />
          </div>

          {/* Team Section */}
          <div style={styles.teamSection}>
            <h2 style={styles.sectionTitle}>👥 Team</h2>
            <div style={styles.teamList}>
              {team.map((member, index) => (
                <TeamCard
                  key={index}
                  name={member.name}
                  role={member.role}
                  emoji={member.emoji}
                  tasks={member.tasks}
                  status={member.status}
                />
              ))}
            </div>
          </div>

        </div>
      </div>
    </div>
  )
}

const styles = {
  app: {
    backgroundColor: "#f4f4f4",
    minHeight: "100vh",
    fontFamily: "Arial, sans-serif",
  },
  content: {
    maxWidth: "1200px",
    margin: "0 auto",
    padding: "30px 20px",
  },
  pageHeader: {
    marginBottom: "30px",
  },
  pageTitle: {
    fontSize: "28px",
    color: "#1a1a2e",
    margin: 0,
  },
  pageSubtitle: {
    color: "#888",
    marginTop: "5px",
  },
  statsRow: {
    display: "flex",
    gap: "20px",
    marginBottom: "30px",
    flexWrap: "wrap",
  },
  middleSection: {
    display: "grid",
    gridTemplateColumns: "1fr 1fr",
    gap: "25px",
  },
  taskSection: {},
  teamSection: {},
  sectionTitle: {
    fontSize: "20px",
    color: "#1a1a2e",
    marginBottom: "15px",
  },
  teamList: {
    display: "flex",
    flexDirection: "column",
    gap: "12px",
  }
}

export default App