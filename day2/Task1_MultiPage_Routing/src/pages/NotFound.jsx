import { Link } from "react-router-dom";

function NotFound() {
  return (
    <section className="page">
      <h1>404 - Page Not Found</h1>
      <p>Sorry, the page you requested does not exist.</p>
      <Link className="primary-button" to="/">
        Back to Home
      </Link>
    </section>
  );
}

export default NotFound;
