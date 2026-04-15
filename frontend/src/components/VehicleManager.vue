<template>
  <section class="card">
    <div class="section-header">
      <h2>Транспорт</h2>
      <button class="button secondary" @click="resetForm">Очистить форму</button>
    </div>

    <form class="form-grid" @submit.prevent="submitVehicle">
      <input v-model="form.brand" placeholder="Марка" required />
      <input v-model="form.model" placeholder="Модель" required />
      <input v-model="form.plate_number" placeholder="Госномер" required />
      <input v-model.number="form.capacity_tons" type="number" min="0.1" step="0.1" placeholder="Грузоподъёмность" required />
      <select v-model="form.status" required>
        <option value="available">available</option>
        <option value="in_service">in_service</option>
        <option value="repair">repair</option>
      </select>
      <button class="button" type="submit">{{ form.id ? 'Обновить' : 'Добавить' }}</button>
    </form>

    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Марка</th>
          <th>Модель</th>
          <th>Госномер</th>
          <th>Тоннаж</th>
          <th>Статус</th>
          <th>Действия</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="vehicle in vehicles" :key="vehicle.id">
          <td>{{ vehicle.id }}</td>
          <td>{{ vehicle.brand }}</td>
          <td>{{ vehicle.model }}</td>
          <td>{{ vehicle.plate_number }}</td>
          <td>{{ vehicle.capacity_tons }}</td>
          <td>{{ vehicle.status }}</td>
          <td>
            <button class="button small" @click="editVehicle(vehicle)">Изменить</button>
            <button class="button danger small" @click="removeVehicle(vehicle.id)">Удалить</button>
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
  vehicles: { type: Array, required: true },
})

const emit = defineEmits(['updated'])

const emptyForm = () => ({
  id: null,
  brand: '',
  model: '',
  plate_number: '',
  capacity_tons: 1,
  status: 'available',
})

const form = reactive(emptyForm())

function resetForm() {
  Object.assign(form, emptyForm())
}

function editVehicle(vehicle) {
  Object.assign(form, vehicle)
}

async function submitVehicle() {
  const payload = {
    brand: form.brand,
    model: form.model,
    plate_number: form.plate_number,
    capacity_tons: Number(form.capacity_tons),
    status: form.status,
  }

  if (form.id) {
    await api.put(`/vehicles/${form.id}`, payload)
  } else {
    await api.post('/vehicles', payload)
  }

  resetForm()
  emit('updated')
}

async function removeVehicle(id) {
  await api.delete(`/vehicles/${id}`)
  emit('updated')
}
</script>
