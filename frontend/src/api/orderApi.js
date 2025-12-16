import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8000/api",
});

export function getOrders() {
  return api.get("/orders");
}
