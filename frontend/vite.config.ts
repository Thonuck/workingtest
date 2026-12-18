import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig(({ command }) => ({
  base: command === "serve" ? "/react/" : "/static/react/",
  plugins: [react()],
  server: {
    proxy: {
      "/api": "http://127.0.0.1:5000",
      "/about": "http://127.0.0.1:5000",
      "/users": "http://127.0.0.1:5000",
      "/wts": "http://127.0.0.1:5000",
      "/exercises": "http://127.0.0.1:5000",
      "/starters": "http://127.0.0.1:5000",
    },
  },
  build: {
    outDir: "../app/static/react",
    emptyOutDir: true,
  },
}));
