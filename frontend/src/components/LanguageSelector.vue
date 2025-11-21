<template>
  <div class="card language-selector">
    <h2 class="card-title">🌍 Language Settings</h2>

    <div class="language-options">
      <!-- Source Language -->
      <div class="form-group">
        <label for="source-lang">Source Language (Optional)</label>
        <select
          id="source-lang"
          v-model="internalSourceLanguage"
          class="select-input"
        >
          <option :value="null">Auto-detect</option>
          <option
            v-for="(name, code) in languages"
            :key="code"
            :value="code"
          >
            {{ name }}
          </option>
        </select>
        <p class="help-text">Leave as "Auto-detect" for automatic language detection</p>
      </div>

      <!-- Target Languages -->
      <div class="form-group">
        <label>Target Languages for Translation (Optional)</label>
        <div class="language-grid">
          <label
            v-for="(name, code) in languages"
            :key="code"
            class="language-checkbox"
          >
            <input
              type="checkbox"
              :value="code"
              v-model="internalTargetLanguages"
            />
            <span>{{ name }}</span>
          </label>
        </div>
        <p class="help-text">
          Select languages to translate to ({{ internalTargetLanguages.length }} selected)
        </p>
      </div>
    </div>
  </div>
</template>

<script>
import { computed } from 'vue'

export default {
  name: 'LanguageSelector',
  props: {
    sourceLanguage: {
      type: String,
      default: null,
    },
    targetLanguages: {
      type: Array,
      default: () => [],
    },
    languages: {
      type: Object,
      default: () => ({}),
    },
  },
  emits: ['update:sourceLanguage', 'update:targetLanguages'],
  setup(props, { emit }) {
    const internalSourceLanguage = computed({
      get: () => props.sourceLanguage,
      set: (value) => emit('update:sourceLanguage', value),
    })

    const internalTargetLanguages = computed({
      get: () => props.targetLanguages,
      set: (value) => emit('update:targetLanguages', value),
    })

    return {
      internalSourceLanguage,
      internalTargetLanguages,
    }
  },
}
</script>

<style scoped>
.language-selector {
  margin-bottom: 1.5rem;
}

.language-options {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-group label {
  font-weight: 500;
  color: var(--text-primary);
}

.select-input {
  padding: 0.75rem;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 1rem;
  background: var(--surface);
  color: var(--text-primary);
  cursor: pointer;
  transition: border-color 0.2s;
}

.select-input:focus {
  outline: none;
  border-color: var(--primary-color);
}

.language-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 0.75rem;
  max-height: 300px;
  overflow-y: auto;
  padding: 1rem;
  background: var(--background);
  border-radius: 8px;
  border: 1px solid var(--border);
}

.language-checkbox {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem;
  border-radius: 6px;
  cursor: pointer;
  transition: background 0.2s;
}

.language-checkbox:hover {
  background: white;
}

.language-checkbox input[type="checkbox"] {
  cursor: pointer;
  width: 18px;
  height: 18px;
}

.language-checkbox span {
  font-size: 0.95rem;
}

.help-text {
  font-size: 0.875rem;
  color: var(--text-secondary);
  margin-top: 0.25rem;
}

@media (max-width: 768px) {
  .language-grid {
    grid-template-columns: 1fr;
    max-height: 250px;
  }
}
</style>
