import { NavLink, Outlet } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function MainLayout() {
  const { user, logout } = useAuth();

  return (
    <div className="app-shell">
      <header className="navbar">
        <div className="brand">Week 8 Secure App</div>

        <nav className="nav-links">
          <NavLink to="/" end>Home</NavLink>
          <NavLink to="/dashboard">Dashboard</NavLink>
          <NavLink to="/admin">Admin</NavLink>

          {!user ? (
            <NavLink to="/login">Login</NavLink>
          ) : (
            <button onClick={logout}>Logout</button>
          )}
        </nav>
      </header>

      <main className="main-content">
        <Outlet />
      </main>

      <footer className="footer">
        Week 8 Day 2 - Protected Routes and Lazy Loading
      </footer>
    </div>
  );
}

export default MainLayout;
