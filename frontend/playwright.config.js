import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./e2e",
  use: { baseURL: "http://localhost:4173" },
  webServer: [
    {
      command: "cd ../backend && python -m uvicorn app.main:app --port 8000",
      port: 8000,
      env: { SANTA_DB: "e2e.db" },
      reuseExistingServer: !process.env.CI,
    },
    {
      command: "npm run build && npx vite preview --port 4173 --strictPort",
      port: 4173,
      reuseExistingServer: !process.env.CI,
    },
  ],
});
