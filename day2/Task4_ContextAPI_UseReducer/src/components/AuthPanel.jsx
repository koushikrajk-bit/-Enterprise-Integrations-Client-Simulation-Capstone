import { useState } from "react";
import { useAuth } from "../hooks";

export default function AuthPanel() {
  const { user, login, logout } = useAuth();
  const [email, setEmail] = useState("demo@example.com");

  function handleLogin(event) {
    event.preventDefault();

    if (email.trim()) {
      login(email.trim());
    }
  }

  return (
    <section className="auth-panel">
      <h2>Authentication</h2>

      {user ? (
        <div>
          <p>Welcome, {user.email}!</p>
          <button onClick={logout}>Logout</button>
        </div>
      ) : (
        <form onSubmit={handleLogin}>
          <label htmlFor="email">Email address</label>

          <input
            id="email"
            type="email"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            required
          />

          <button type="submit">Login</button>
        </form>
      )}
    </section>
  );
}
