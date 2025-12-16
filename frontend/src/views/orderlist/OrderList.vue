
<template>
  <ul>
    <li v-for="o in orders" :key="o.orderId">
      주문 {{ o.orderId }} - {{ o.amount }}원
    </li>
  </ul>
</template>
<script setup>
import { onMounted, ref } from "vue";
import { getOrders } from "@/api/orderApi";

const orders = ref([]);

onMounted(async () => {
  const res = await getOrders();
  orders.value = res.data;
});
</script>
<style scoped>

</style>
