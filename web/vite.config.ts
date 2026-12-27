import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react(), tailwindcss()],
  resolve: { alias: { "@": "/src" } },
  // The traces are outside web/, so the development server needs permission.
  server: { fs: { allow: [".", "../experiments"] } },
});
