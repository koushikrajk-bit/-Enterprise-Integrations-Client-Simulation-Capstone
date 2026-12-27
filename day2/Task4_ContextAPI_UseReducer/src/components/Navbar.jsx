import { useAuth, useCart, useTheme } from "../hooks";

export default function Navbar({ onCartClick }) {
  const { user, logout } = useAuth();
  const { cartCount } = useCart();
  const { theme, toggleTheme } = useTheme();

  return (
    <header className="navbar">
      <div className="brand">Week 8 Store</div>

      <div className="navbar-actions">
        <span className="user-status">
          {user ? user.email : "Guest"}
        </span>

        {user && (
          <button className="nav-button" onClick={logout}>
            Logout
          </button>
        )}

        <button className="nav-button" onClick={toggleTheme}>
          {theme === "light" ? "Dark Mode" : "Light Mode"}
        </button>

        <button className="cart-button" onClick={onCartClick}>
          Cart ({cartCount})
        </button>
      </div>
    </header>
  );
}
