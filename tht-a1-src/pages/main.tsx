import { createRoot } from "react-dom/client";
import { Studio } from "@/components/studio";
import "@/studio.css";

const el = document.getElementById("root");
if (!el) throw new Error("Thiếu #root");
createRoot(el).render(<Studio />);
