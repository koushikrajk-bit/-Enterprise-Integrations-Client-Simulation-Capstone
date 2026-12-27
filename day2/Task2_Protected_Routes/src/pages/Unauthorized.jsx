import { Link } from "react-router-dom";

function Unauthorized() {
  return (
    <section className="page">
      <h1>403 - Unauthorized</h1>
      <p>You do not have permission to access the Admin Panel.</p>
      <Link to="/">Return Home</Link>
    </section>
  );
}

export default Unauthorized;
