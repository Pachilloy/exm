<template>
  <section class="card">
    <div class="section-header">
      <h2>Заказы на перевозку</h2>
      <button class="button secondary" @click="resetForm">Очистить форму</button>
    </div>

    <form class="form-grid" @submit.prevent="submitOrder">
      <input v-model="form.cargo_name" placeholder="Название груза" required />
      <input v-model.number="form.weight_tons" type="number" min="0.1" step="0.1" placeholder="Вес, т" required />
      <input v-model="form.departure_point" placeholder="Пункт отправления" required />
      <input v-model="form.destination_point" placeholder="Пункт назначения" required />
      <input v-model="form.delivery_date" type="date" required />
      <select v-model="form.status" required>
        <option value="new">new</option>
        <option value="in_progress">in_progress</option>
        <option value="delivered">delivered</option>
      </select>
      <select v-model="form.vehicle_id">
        <option :value="null">Без назначения</option>
        <option v-for="vehicle in vehicles" :key="vehicle.id" :value="vehicle.id">
          {{ vehicle.brand }} {{ vehicle.model }} ({{ vehicle.plate_number }})
        </option>
      </select>
      <button class="button" type="submit">{{ form.id ? 'Обновить' : 'Создать' }}</button>
    </form>

    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Груз</th>
          <th>Вес</th>
          <th>Маршрут</th>
          <th>Дата</th>
          <th>Статус</th>
          <th>Транспорт</th>
          <th>Действия</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="order in orders" :key="order.id">
          <td>{{ order.id }}</td>
          <td>{{ order.cargo_name }}</td>
          <td>{{ order.weight_tons }}</td>
          <td>{{ order.departure_point }} → {{ order.destination_point }}</td>
          <td>{{ order.delivery_date }}</td>
          <td>{{ order.status }}</td>
          <td>{{ order.vehicle ? `${order.vehicle.brand} ${order.vehicle.model}` : 'Не назначен' }}</td>
          <td>
            <button class="button small" @click="editOrder(order)">Изменить</button>
            <button class="button danger small" @click="removeOrder(order.id)">Удалить</button>
          </td>
        </tr>
      </tbody>
    </table>
  </section>
</template>

<script setup>
import { reactive } from 'vue'
import api from '../services/api'

const props = defineProps({
  orders: { type: Array, required: true },
  vehicles: { type: Array, required: true },
})

const emit = defineEmits(['updated'])

const today = new Date().toISOString().slice(0, 10)

const emptyForm = () => ({
  id: null,
  cargo_name: '',
  weight_tons: 1,
  departure_point: '',
  destination_point: '',
  delivery_date: today,
  status: 'new',
  vehicle_id: null,
})

const form = reactive(emptyForm())

function resetForm() {
  Object.assign(form, emptyForm())
}

function editOrder(order) {
  Object.assign(form, {
    id: order.id,
    cargo_name: order.cargo_name,
    weight_tons: order.weight_tons,
    departure_point: order.departure_point,
    destination_point: order.destination_point,
    delivery_date: order.delivery_date,
    status: order.status,
    vehicle_id: order.vehicle_id,
  })
}

async function submitOrder() {
  const payload = {
    cargo_name: form.cargo_name,
    weight_tons: Number(form.weight_tons),
    departure_point: form.departure_point,
    destination_point: form.destination_point,
    delivery_date: form.delivery_date,
    status: form.status,
    vehicle_id: form.vehicle_id || null,
  }

  if (form.id) {
    await api.put(`/orders/${form.id}`, payload)
  } else {
    await api.post('/orders', payload)
  }

  resetForm()
  emit('updated')
}

async function removeOrder(id) {
  await api.delete(`/orders/${id}`)
  emit('updated')
}
</script>
