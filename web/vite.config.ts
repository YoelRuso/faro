import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react()],
  // The traces are outside web/, so the development server needs permission.
  server: { fs: { allow: [".", "../experiments"] } },
});
