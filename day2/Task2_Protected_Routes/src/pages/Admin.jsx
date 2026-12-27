import { useAuth } from "../context/AuthContext";

function Admin() {
  const { user } = useAuth();

  return (
    <section className="page">
      <h1>Admin Panel</h1>
      <p>Welcome, {user.email}.</p>
      <p>Only administrators can see this page.</p>
    </section>
  );
}

export default Admin;
