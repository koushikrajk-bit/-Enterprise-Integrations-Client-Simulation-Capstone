import Home from "./pages/Home";
import "./App.css";

function App() {
  return (
    <div className="app-shell">
      <header className="navbar">
        <div className="brand">Week 8 - Registration Portal</div>
      </header>

      <main className="main-content">
        <Home />
      </main>

      <footer className="footer">
        Day 2 - Task 3: Controlled Forms and Validation
      </footer>
    </div>
  );
}

export default App;
