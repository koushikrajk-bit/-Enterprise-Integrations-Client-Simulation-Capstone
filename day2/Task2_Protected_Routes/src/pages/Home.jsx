import { Link } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function Home() {
  const { user, logout } = useAuth();

  return (
    <section className="page">
      <h1>Protected Routes Demo</h1>

      {user ? (
        <>
          <h2>Welcome, {user.email}!</h2>
          <p>Your role: {user.role}</p>
          <button onClick={logout}>Logout</button>
        </>
      ) : (
        <p>You are browsing as a guest. Please login to access protected pages.</p>
      )}

      <div className="hero-card">
        <h2>Protected Dashboard</h2>
        <Link to="/dashboard">Open Dashboard</Link>
      </div>

      <div className="hero-card">
        <h2>Admin Panel</h2>
        <Link to="/admin">Open Admin Panel</Link>
      </div>
    </section>
  );
}

export default Home;
