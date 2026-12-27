import { Link } from "react-router-dom";

function Home() {
  return (
    <section className="page">
      <h1>Welcome to Week 8 Store</h1>
      <p>Learn React Router through a simple product store.</p>

      <div className="hero-card">
        <h2>Explore Our Products</h2>
        <p>Browse books, electronics, and accessories.</p>
        <Link className="primary-button" to="/products">
          View Products
        </Link>
      </div>
    </section>
  );
}

export default Home;
