<template>
  <main class="container">
    <header class="hero">
      <div>
        <h1>Информационная система грузовых перевозок</h1>
        <p>Full-stack приложение: FastAPI + SQLite + Vue 3</p>
      </div>
      <button class="button" @click="loadData">Обновить данные</button>
    </header>

    <section class="stats-grid">
      <div class="stat-card">
        <span>Транспорт</span>
        <strong>{{ vehicles.length }}</strong>
      </div>
      <div class="stat-card">
        <span>Заказы</span>
        <strong>{{ orders.length }}</strong>
      </div>
      <div class="stat-card">
        <span>Новые заказы</span>
        <strong>{{ newOrders }}</strong>
      </div>
    </section>

    <p v-if="errorMessage" class="error-box">{{ errorMessage }}</p>

    <VehicleManager :vehicles="vehicles" @updated="loadData" />
    <OrderManager :orders="orders" :vehicles="vehicles" @updated="loadData" />
  </main>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import OrderManager from './components/OrderManager.vue'
import VehicleManager from './components/VehicleManager.vue'
import api from './services/api'

const vehicles = ref([])
const orders = ref([])
const errorMessage = ref('')

const newOrders = computed(() => orders.value.filter((order) => order.status === 'new').length)

async function loadData() {
  try {
    errorMessage.value = ''
    const [vehicleResponse, orderResponse] = await Promise.all([
      api.get('/vehicles'),
      api.get('/orders'),
    ])
    vehicles.value = vehicleResponse.data
    orders.value = orderResponse.data
  } catch (error) {
    errorMessage.value = 'Не удалось загрузить данные. Проверьте, запущен ли backend на http://127.0.0.1:8000.'
    console.error(error)
  }
}

onMounted(loadData)
</script>
