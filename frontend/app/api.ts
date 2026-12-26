// import axios from "axios";

// const api=axios.create({
//     baseURL:process.env.NEXT_PUBLIC_API_URL +"api/"
// })
// export default api

import axios from "axios";

const baseUrl = (process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000").replace(/\/+$/, "");

const api = axios.create({
  baseURL: `${baseUrl}/api/`,
  withCredentials: true, // envoie le cookie de session au backend
});

// Lit la valeur d'un cookie par son nom
function getCookie(name: string): string | null {
  const match = document.cookie
    .split("; ")
    .find((row) => row.startsWith(`${name}=`));
  return match ? decodeURIComponent(match.split("=")[1]) : null;
}

const SAFE_METHODS = ["get", "head", "options"];

api.interceptors.request.use((config) => {
  const method = (config.method ?? "get").toLowerCase();
  if (!SAFE_METHODS.includes(method)) {
    const token = getCookie("csrftoken");
    if (token) config.headers["X-CSRFToken"] = token;
  }
  return config;
});

export default api;