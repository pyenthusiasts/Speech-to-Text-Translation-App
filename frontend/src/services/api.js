import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const apiService = {
  async getLanguages() {
    const response = await apiClient.get('/api/languages')
    return response.data
  },

  async transcribe(file, language = null) {
    const formData = new FormData()
    formData.append('file', file)
    if (language) {
      formData.append('language', language)
    }

    const response = await apiClient.post('/api/transcribe', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })
    return response.data
  },

  async translate(text, sourceLanguage, targetLanguages) {
    const formData = new FormData()
    formData.append('text', text)
    formData.append('source_language', sourceLanguage)
    formData.append('target_languages', targetLanguages.join(','))

    const response = await apiClient.post('/api/translate', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })
    return response.data
  },

  async processAudio(file, sourceLanguage = null, targetLanguages = []) {
    const formData = new FormData()
    formData.append('file', file)
    if (sourceLanguage) {
      formData.append('source_language', sourceLanguage)
    }
    if (targetLanguages.length > 0) {
      formData.append('target_languages', targetLanguages.join(','))
    }

    const response = await apiClient.post('/api/process', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })
    return response.data
  },
}

export default apiService
