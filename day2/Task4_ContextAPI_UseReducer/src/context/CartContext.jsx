import {
  createContext,
  useContext,
  useMemo,
  useReducer,
} from "react";

import {
  cartReducer,
  initialCartState,
} from "../reducers/cartReducer";

const CartContext = createContext(null);

export function CartProvider({ children }) {
  const [state, dispatch] = useReducer(
    cartReducer,
    initialCartState
  );

  const cartCount = state.items.reduce(
    (total, item) => total + item.quantity,
    0
  );

  const cartTotal = state.items.reduce(
    (total, item) => total + item.price * item.quantity,
    0
  );

  const value = useMemo(() => ({
    items: state.items,
    cartCount,
    cartTotal,
    dispatch,
  }), [state.items, cartCount, cartTotal]);

  return (
    <CartContext.Provider value={value}>
      {children}
    </CartContext.Provider>
  );
}

export function useCart() {
  const context = useContext(CartContext);

  if (!context) {
    throw new Error("useCart must be used inside CartProvider");
  }

  return context;
}
