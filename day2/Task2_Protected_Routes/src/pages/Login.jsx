import { useState } from "react";
import { useAuth } from "../context/AuthContext";
import { useLocation, useNavigate } from "react-router-dom";

function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const [email, setEmail] = useState("demo@example.com");
  const [role, setRole] = useState("user");

  function handleSubmit(event) {
    event.preventDefault();
    login(email, role);

    const destination = location.state?.from?.pathname || "/";
    navigate(destination, { replace: true });
  }

  return (
    <section className="page">
      <h1>Login</h1>
      <p>Use this demo form to test protected routes.</p>

      <form className="form-card" onSubmit={handleSubmit}>
        <label htmlFor="email">Email</label>
        <input
          id="email"
          type="email"
          value={email}
          onChange={(event) => setEmail(event.target.value)}
          required
        />

        <label htmlFor="role">Choose role</label>
        <select
          id="role"
          value={role}
          onChange={(event) => setRole(event.target.value)}
        >
          <option value="user">Normal User</option>
          <option value="admin">Admin</option>
        </select>

        <button type="submit">Login</button>
      </form>
    </section>
  );
}

export default Login;
