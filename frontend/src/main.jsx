import React from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

function App() {
  return (
    <main>
      <h1>Einsatzplaner Drohnenflug</h1>
      <p>Startseite (Platzhalter)</p>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
