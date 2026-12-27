import { useCart } from "../hooks";

const products = [
  { id: 1, name: "Wireless Headphones", price: 2500 },
  { id: 2, name: "Mechanical Keyboard", price: 4500 },
  { id: 3, name: "USB-C Hub", price: 1800 },
];

export default function ProductList() {
  const { dispatch } = useCart();

  function addToCart(product) {
    dispatch({
      type: "ADD_ITEM",
      payload: product,
    });
  }

  return (
    <section className="products-section">
      <h2>Our Products</h2>

      <div className="products-grid">
        {products.map((product) => (
          <article className="product-card" key={product.id}>
            <h3>{product.name}</h3>
            <p>?{product.price.toLocaleString("en-IN")}</p>

            <button onClick={() => addToCart(product)}>
              Add to Cart
            </button>
          </article>
        ))}
      </div>
    </section>
  );
}
