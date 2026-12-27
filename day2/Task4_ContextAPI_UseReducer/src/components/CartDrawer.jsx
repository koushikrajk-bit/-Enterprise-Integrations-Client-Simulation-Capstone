import { useCart } from "../hooks";

export default function CartDrawer({ isOpen, onClose }) {
  const { items, cartTotal, dispatch } = useCart();

  if (!isOpen) return null;

  return (
    <div className="cart-overlay">
      <aside className="cart-drawer">
        <div className="cart-header">
          <h2>Shopping Cart</h2>
          <button onClick={onClose}>Close</button>
        </div>

        {items.length === 0 ? (
          <p>Your cart is empty.</p>
        ) : (
          <>
            {items.map((item) => (
              <div className="cart-item" key={item.id}>
                <div>
                  <h3>{item.name}</h3>
                  <p>?{item.price.toLocaleString("en-IN")}</p>
                </div>

                <div className="quantity-controls">
                  <button
                    onClick={() =>
                      dispatch({
                        type: "UPDATE_QTY",
                        payload: {
                          id: item.id,
                          quantity: item.quantity - 1,
                        },
                      })
                    }
                  >
                    -
                  </button>

                  <span>{item.quantity}</span>

                  <button
                    onClick={() =>
                      dispatch({
                        type: "UPDATE_QTY",
                        payload: {
                          id: item.id,
                          quantity: item.quantity + 1,
                        },
                      })
                    }
                  >
                    +
                  </button>
                </div>

                <button
                  className="remove-button"
                  onClick={() =>
                    dispatch({
                      type: "REMOVE_ITEM",
                      payload: item.id,
                    })
                  }
                >
                  Remove
                </button>
              </div>
            ))}

            <h3>
              Total: ?{cartTotal.toLocaleString("en-IN")}
            </h3>

            <button
              className="clear-button"
              onClick={() => dispatch({ type: "CLEAR_CART" })}
            >
              Clear Cart
            </button>
          </>
        )}
      </aside>
    </div>
  );
}
