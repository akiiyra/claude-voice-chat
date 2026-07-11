import { defineConfig } from "vite";

export default defineConfig({
  server: {
    proxy: {
      "/api/token": "http://localhost:3002",
    },
  },
});
