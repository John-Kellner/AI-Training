import React from "react";
import { createRoot } from "react-dom/client";
import "./design/tokens.css";
import "./design/components.css";
import Startseite from "./Startseite.jsx";

createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <Startseite />
  </React.StrictMode>,
);
