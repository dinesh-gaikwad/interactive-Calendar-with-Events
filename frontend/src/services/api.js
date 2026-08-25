import axios from 'axios';
const api = axios.create({baseURL: import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000/api'});
export const eventApi = {
  list: () => api.get('/events/'),
  create: data => api.post('/events/', data),
  update: (id,data) => api.put(`/events/${id}/`,data),
  remove: id => api.delete(`/events/${id}/`)
};
export default api;
