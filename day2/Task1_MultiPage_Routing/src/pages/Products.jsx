import { Link, useSearchParams } from "react-router-dom";

const products = [
  { id: 42, name: "React Programming Book", category: "books", price: 650 },
  { id: 43, name: "JavaScript Guide", category: "books", price: 500 },
  { id: 44, name: "Wireless Headphones", category: "electronics", price: 1800 },
  { id: 45, name: "Mechanical Keyboard", category: "electronics", price: 2500 },
  { id: 46, name: "Travel Backpack", category: "accessories", price: 1200 }
];

function Products() {
  const [searchParams, setSearchParams] = useSearchParams();
  const selectedCategory = searchParams.get("category") || "all";

  const filteredProducts = selectedCategory === "all"
    ? products
    : products.filter(
        (product) => product.category === selectedCategory
      );

  function handleCategoryChange(event) {
    const category = event.target.value;

    if (category === "all") {
      setSearchParams({});
    } else {
      setSearchParams({ category });
    }
  }

  return (
    <section className="page">
      <h1>Our Products</h1>
      <p>Filter products using URL query parameters.</p>

      <label htmlFor="category">Select category: </label>

      <select
        id="category"
        value={selectedCategory}
        onChange={handleCategoryChange}
      >
        <option value="all">All Products</option>
        <option value="books">Books</option>
        <option value="electronics">Electronics</option>
        <option value="accessories">Accessories</option>
      </select>

      <div className="product-grid">
        {filteredProducts.map((product) => (
          <article className="product-card" key={product.id}>
            <h2>{product.name}</h2>
            <p>Category: {product.category}</p>
            <p>Price: ₹{product.price}</p>

            <Link to={`/products/${product.id}`}>
              View Details
            </Link>
          </article>
        ))}
      </div>

      {filteredProducts.length === 0 && <p>No products found.</p>}
    </section>
  );
}

export default Products;
