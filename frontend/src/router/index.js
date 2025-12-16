import { createRouter, createWebHistory } from "vue-router";

const pages = import.meta.glob("../views/**/*.vue");

const routes = Object.keys(pages).map((path) => {
  // ../views/orderlist/OrderList.vue
  const name = path
    .replace("../views/", "")
    .replace(".vue", "");

  const routePath =
    name.toLowerCase() === "homeview"
      ? "/"
      : "/" + name.replace("View", "").toLowerCase();

  return {
    path: routePath,
    name,
    component: pages[path],
  };
});

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
