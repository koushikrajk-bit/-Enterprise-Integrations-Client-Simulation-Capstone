import { useState } from "react";
import { useTheme } from "../hooks";
import Navbar from "../components/Navbar";
import AuthPanel from "../components/AuthPanel";
import ProductList from "../components/ProductList";
import CartDrawer from "../components/CartDrawer";

export default function Home() {
  const [isCartOpen, setIsCartOpen] = useState(false);
  const { theme } = useTheme();

  return (
    <div className={`app-container ${theme}`}>
      <Navbar onCartClick={() => setIsCartOpen(true)} />

      <main className="main-content">
        <section className="welcome-section">
          <h1>Global State Management Demo</h1>
          <p>
            Explore Theme Context, Authentication Context,
            and Shopping Cart with useReducer.
          </p>
        </section>

        <AuthPanel />
        <ProductList />
      </main>

      <CartDrawer
        isOpen={isCartOpen}
        onClose={() => setIsCartOpen(false)}
      />
    </div>
  );
}
