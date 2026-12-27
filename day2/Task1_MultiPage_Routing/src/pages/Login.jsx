import { useNavigate, useLocation } from "react-router-dom";

function Login() {
  const navigate = useNavigate();
  const location = useLocation();

  function handleLogin(event) {
    event.preventDefault();

    const destination = location.state?.from?.pathname || "/";
    alert("Login successful!");
    navigate(destination, { replace: true });
  }

  return (
    <section className="page">
      <h1>Login</h1>

      <form onSubmit={handleLogin} className="form-card">
        <label htmlFor="email">Email</label>
        <input id="email" type="email" placeholder="Enter email" required />

        <label htmlFor="password">Password</label>
        <input id="password" type="password" placeholder="Enter password" required />

        <button className="primary-button" type="submit">
          Login
        </button>
      </form>
    </section>
  );
}

export default Login;
