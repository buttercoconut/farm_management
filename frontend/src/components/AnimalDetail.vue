<template>
  <div>
    <h2>Animal Detail</h2>
    <div v-if="animal">
      <p><strong>ID:</strong> {{ animal.id }}</p>
      <p><strong>Breed:</strong> {{ animal.breed }}</p>
      <p><strong>Birth Date:</strong> {{ animal.birth_date }}</p>
      <p><strong>Weight:</strong> {{ animal.weight }} kg</p>
      <p><strong>Health Record ID:</strong> {{ animal.health_record_id }}</p>
    </div>
    <div v-else>
      <p>Loading...</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const animal = ref(null)
const animalId = 1 // placeholder, in real app this comes from route params

onMounted(async () => {
  try {
    const res = await axios.get(`http://localhost:8000/api/animals/${animalId}`)
    animal.value = res.data
  } catch (e) {
    console.error(e)
  }
})
</script>

<style scoped>
/* Add component specific styles here */
</style>
