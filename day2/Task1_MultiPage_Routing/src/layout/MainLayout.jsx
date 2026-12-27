import { NavLink, Outlet } from "react-router-dom";
import Breadcrumbs from "../components/Breadcrumbs";

function MainLayout() {
  return (
    <div className="app-shell">
      <header className="navbar">
        <div className="brand">Week 8 Store</div>

        <nav className="nav-links">
          <NavLink to="/" end>Home</NavLink>
          <NavLink to="/products">Products</NavLink>
          <NavLink to="/create-product">Create Product</NavLink>
          <NavLink to="/login">Login</NavLink>
        </nav>
      </header>

      <main className="main-content">
        <Breadcrumbs />
        <Outlet />
      </main>

      <footer className="footer">
        Week 8 Day 2 - React Router Practice
      </footer>
    </div>
  );
}

export default MainLayout;
