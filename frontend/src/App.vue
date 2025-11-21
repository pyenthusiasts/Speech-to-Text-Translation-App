<template>
  <div id="app">
    <header class="app-header">
      <h1>🎙️ Speech-to-Text & Translation</h1>
      <p class="subtitle">Record or upload audio, transcribe, and translate</p>
    </header>

    <main class="container">
      <AudioInput
        @file-selected="handleFileSelected"
        @recording-complete="handleRecordingComplete"
        :is-processing="isProcessing"
      />

      <LanguageSelector
        v-model:source-language="sourceLanguage"
        v-model:target-languages="targetLanguages"
        :languages="availableLanguages"
      />

      <button
        class="btn btn-primary btn-large"
        @click="processAudio"
        :disabled="!audioFile || isProcessing"
      >
        {{ isProcessing ? 'Processing...' : 'Transcribe & Translate' }}
      </button>

      <ResultsDisplay
        v-if="results"
        :transcription="results.transcription"
        :translations="results.translations"
        :source-language="sourceLanguage"
        :target-languages="targetLanguages"
        :available-languages="availableLanguages"
        @download="handleDownload"
      />

      <div v-if="error" class="error-message">
        {{ error }}
      </div>
    </main>

    <footer class="app-footer">
      <p>Powered by OpenAI Whisper & Deep Translator</p>
    </footer>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import AudioInput from './components/AudioInput.vue'
import LanguageSelector from './components/LanguageSelector.vue'
import ResultsDisplay from './components/ResultsDisplay.vue'
import { apiService } from './services/api'

export default {
  name: 'App',
  components: {
    AudioInput,
    LanguageSelector,
    ResultsDisplay,
  },
  setup() {
    const audioFile = ref(null)
    const sourceLanguage = ref(null)
    const targetLanguages = ref([])
    const availableLanguages = ref({})
    const results = ref(null)
    const error = ref(null)
    const isProcessing = ref(false)

    const loadLanguages = async () => {
      try {
        const response = await apiService.getLanguages()
        availableLanguages.value = response.languages
      } catch (err) {
        error.value = 'Failed to load languages'
        console.error(err)
      }
    }

    const handleFileSelected = (file) => {
      audioFile.value = file
      results.value = null
      error.value = null
    }

    const handleRecordingComplete = (blob) => {
      audioFile.value = new File([blob], 'recording.webm', { type: 'audio/webm' })
      results.value = null
      error.value = null
    }

    const processAudio = async () => {
      if (!audioFile.value) return

      isProcessing.value = true
      error.value = null
      results.value = null

      try {
        const response = await apiService.processAudio(
          audioFile.value,
          sourceLanguage.value,
          targetLanguages.value
        )
        results.value = response
      } catch (err) {
        error.value = err.message || 'Failed to process audio'
        console.error(err)
      } finally {
        isProcessing.value = false
      }
    }

    const handleDownload = (format) => {
      if (!results.value) return

      const content = generateDownloadContent(format, results.value)
      const blob = new Blob([content], { type: getContentType(format) })
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `transcript.${format}`
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
      URL.revokeObjectURL(url)
    }

    const generateDownloadContent = (format, data) => {
      const transcription = data.transcription
      const translations = data.translations

      if (format === 'txt') {
        let content = `TRANSCRIPTION (${transcription.language}):\n${transcription.text}\n\n`
        if (translations && Object.keys(translations).length > 0) {
          content += 'TRANSLATIONS:\n\n'
          for (const [lang, text] of Object.entries(translations)) {
            content += `${availableLanguages.value[lang] || lang}:\n${text}\n\n`
          }
        }
        return content
      } else if (format === 'json') {
        return JSON.stringify(data, null, 2)
      } else if (format === 'srt') {
        return generateSRT(transcription.segments)
      }
      return ''
    }

    const generateSRT = (segments) => {
      if (!segments || segments.length === 0) return ''

      return segments
        .map((seg, i) => {
          const start = formatSRTTime(seg.start)
          const end = formatSRTTime(seg.end)
          return `${i + 1}\n${start} --> ${end}\n${seg.text}\n`
        })
        .join('\n')
    }

    const formatSRTTime = (seconds) => {
      const hours = Math.floor(seconds / 3600)
      const minutes = Math.floor((seconds % 3600) / 60)
      const secs = Math.floor(seconds % 60)
      const ms = Math.floor((seconds % 1) * 1000)
      return `${pad(hours)}:${pad(minutes)}:${pad(secs)},${pad(ms, 3)}`
    }

    const pad = (num, size = 2) => String(num).padStart(size, '0')

    const getContentType = (format) => {
      const types = {
        txt: 'text/plain',
        json: 'application/json',
        srt: 'text/plain',
      }
      return types[format] || 'text/plain'
    }

    onMounted(() => {
      loadLanguages()
    })

    return {
      audioFile,
      sourceLanguage,
      targetLanguages,
      availableLanguages,
      results,
      error,
      isProcessing,
      handleFileSelected,
      handleRecordingComplete,
      processAudio,
      handleDownload,
    }
  },
}
</script>
