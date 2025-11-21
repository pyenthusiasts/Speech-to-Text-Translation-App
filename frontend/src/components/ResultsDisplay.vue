<template>
  <div class="results-display">
    <!-- Transcription Result -->
    <div class="card">
      <h2 class="card-title">📝 Transcription</h2>
      <div class="transcription-content">
        <div class="language-badge">
          {{ availableLanguages[transcription.language] || transcription.language }}
        </div>
        <p class="transcription-text">{{ transcription.text }}</p>

        <div v-if="transcription.duration" class="metadata">
          <span>Duration: {{ formatDuration(transcription.duration) }}</span>
          <span v-if="transcription.segments">
            • {{ transcription.segments.length }} segments
          </span>
        </div>
      </div>
    </div>

    <!-- Translations -->
    <div v-if="translations && Object.keys(translations).length > 0" class="card">
      <h2 class="card-title">🌐 Translations</h2>
      <div class="translations-list">
        <div
          v-for="(text, langCode) in translations"
          :key="langCode"
          class="translation-item"
        >
          <h3 class="translation-language">
            {{ availableLanguages[langCode] || langCode }}
          </h3>
          <p class="translation-text">{{ text }}</p>
        </div>
      </div>
    </div>

    <!-- Download Options -->
    <div class="card download-section">
      <h2 class="card-title">💾 Download Transcript</h2>
      <div class="download-buttons">
        <button class="btn btn-secondary" @click="$emit('download', 'txt')">
          <span>📄</span>
          <span>Download as TXT</span>
        </button>
        <button class="btn btn-secondary" @click="$emit('download', 'json')">
          <span>📋</span>
          <span>Download as JSON</span>
        </button>
        <button
          v-if="transcription.segments && transcription.segments.length > 0"
          class="btn btn-secondary"
          @click="$emit('download', 'srt')"
        >
          <span>🎬</span>
          <span>Download as SRT</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ResultsDisplay',
  props: {
    transcription: {
      type: Object,
      required: true,
    },
    translations: {
      type: Object,
      default: () => ({}),
    },
    sourceLanguage: {
      type: String,
      default: null,
    },
    targetLanguages: {
      type: Array,
      default: () => [],
    },
    availableLanguages: {
      type: Object,
      default: () => ({}),
    },
  },
  emits: ['download'],
  setup() {
    const formatDuration = (seconds) => {
      const mins = Math.floor(seconds / 60)
      const secs = Math.floor(seconds % 60)
      return `${mins}:${secs.toString().padStart(2, '0')}`
    }

    return {
      formatDuration,
    }
  },
}
</script>

<style scoped>
.results-display {
  margin-top: 2rem;
}

.transcription-content {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.language-badge {
  display: inline-block;
  padding: 0.375rem 0.75rem;
  background: var(--primary-color);
  color: white;
  border-radius: 20px;
  font-size: 0.875rem;
  font-weight: 500;
  width: fit-content;
}

.transcription-text {
  font-size: 1.125rem;
  line-height: 1.8;
  color: var(--text-primary);
  padding: 1rem;
  background: var(--background);
  border-radius: 8px;
  border-left: 4px solid var(--primary-color);
}

.metadata {
  font-size: 0.875rem;
  color: var(--text-secondary);
}

.translations-list {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.translation-item {
  padding: 1rem;
  background: var(--background);
  border-radius: 8px;
  border-left: 4px solid var(--success-color);
}

.translation-language {
  font-size: 1rem;
  font-weight: 600;
  color: var(--success-color);
  margin-bottom: 0.5rem;
}

.translation-text {
  font-size: 1rem;
  line-height: 1.6;
  color: var(--text-primary);
}

.download-section {
  background: linear-gradient(135deg, #f0f9ff, #e0f2fe);
  border: 2px solid #bae6fd;
}

.download-buttons {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
}

.download-buttons .btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 1rem;
  font-size: 1rem;
}

@media (max-width: 768px) {
  .download-buttons {
    grid-template-columns: 1fr;
  }

  .transcription-text {
    font-size: 1rem;
  }
}
</style>
