import { useState } from "react";
import { useNavigate } from "react-router-dom";

function CreateProduct() {
  const navigate = useNavigate();
  const [name, setName] = useState("");

  function handleSubmit(event) {
    event.preventDefault();

    if (!name.trim()) return;

    alert(`Product "${name}" created successfully!`);
    navigate("/products");
  }

  return (
    <section className="page">
      <h1>Create Product</h1>

      <form onSubmit={handleSubmit} className="form-card">
        <label htmlFor="productName">Product name</label>
        <input
          id="productName"
          value={name}
          onChange={(event) => setName(event.target.value)}
          placeholder="Enter product name"
          required
        />

        <button className="primary-button" type="submit">
          Create Product
        </button>
      </form>
    </section>
  );
}

export default CreateProduct;
