import { Link, useParams } from "react-router-dom";

const products = [
  { id: 42, name: "React Programming Book", category: "books", price: 650 },
  { id: 43, name: "JavaScript Guide", category: "books", price: 500 },
  { id: 44, name: "Wireless Headphones", category: "electronics", price: 1800 },
  { id: 45, name: "Mechanical Keyboard", category: "electronics", price: 2500 },
  { id: 46, name: "Travel Backpack", category: "accessories", price: 1200 }
];

function ProductDetail() {
  const { id } = useParams();

  const product = products.find((item) => item.id === Number(id));

  if (!product) {
    return (
      <section className="page">
        <h1>Product Not Found</h1>
        <p>No product exists with ID {id}.</p>
        <Link to="/products">Back to Products</Link>
      </section>
    );
  }

  return (
    <section className="page">
      <h1>Product Details</h1>
      <div className="product-card detail-card">
        <h2>{product.name}</h2>
        <p><strong>Product ID:</strong> {id}</p>
        <p><strong>Category:</strong> {product.category}</p>
        <p><strong>Price:</strong> ?{product.price}</p>
        <Link to="/products">Back to Products</Link>
      </div>
    </section>
  );
}

export default ProductDetail;

