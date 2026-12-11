import type { Config } from "tailwindcss";

export default {
  content: ["./app/**/*.{js,ts,jsx,tsx}", "./components/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#162018",
        cream: "#f7f5ed",
        sage: "#dbe7d4",
        moss: "#3e6648",
        coral: "#dc6b4c",
      },
    },
  },
  plugins: [],
} satisfies Config;
