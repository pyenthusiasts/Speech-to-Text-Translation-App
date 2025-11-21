<template>
  <div class="card audio-input">
    <h2 class="card-title">📁 Audio Input</h2>

    <div class="input-methods">
      <!-- File Upload -->
      <div class="upload-section">
        <label for="file-upload" class="file-upload-label">
          <span class="icon">📤</span>
          <span>{{ fileName || 'Click to upload audio file' }}</span>
          <input
            id="file-upload"
            type="file"
            accept="audio/*"
            @change="handleFileChange"
            :disabled="isProcessing"
          />
        </label>
        <p class="help-text">Supported: MP3, WAV, M4A, OGG, FLAC, WebM</p>
      </div>

      <div class="divider">OR</div>

      <!-- Audio Recorder -->
      <div class="recorder-section">
        <button
          class="btn btn-record"
          :class="{ 'recording': isRecording }"
          @click="toggleRecording"
          :disabled="isProcessing"
        >
          <span class="record-icon">{{ isRecording ? '⏹️' : '🎙️' }}</span>
          <span>{{ isRecording ? 'Stop Recording' : 'Start Recording' }}</span>
        </button>
        <p v-if="isRecording" class="recording-time">{{ recordingTime }}s</p>
      </div>
    </div>

    <div v-if="audioPreview" class="audio-preview">
      <h3>Preview:</h3>
      <audio :src="audioPreview" controls></audio>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  name: 'AudioInput',
  props: {
    isProcessing: {
      type: Boolean,
      default: false,
    },
  },
  emits: ['file-selected', 'recording-complete'],
  setup(props, { emit }) {
    const selectedFile = ref(null)
    const isRecording = ref(false)
    const mediaRecorder = ref(null)
    const audioChunks = ref([])
    const recordingTime = ref(0)
    const recordingInterval = ref(null)
    const audioPreview = ref(null)

    const fileName = computed(() => selectedFile.value?.name)

    const handleFileChange = (event) => {
      const file = event.target.files[0]
      if (file) {
        selectedFile.value = file
        audioPreview.value = URL.createObjectURL(file)
        emit('file-selected', file)
      }
    }

    const toggleRecording = async () => {
      if (isRecording.value) {
        stopRecording()
      } else {
        await startRecording()
      }
    }

    const startRecording = async () => {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
        mediaRecorder.value = new MediaRecorder(stream)
        audioChunks.value = []
        recordingTime.value = 0

        mediaRecorder.value.ondataavailable = (event) => {
          audioChunks.value.push(event.data)
        }

        mediaRecorder.value.onstop = () => {
          const blob = new Blob(audioChunks.value, { type: 'audio/webm' })
          audioPreview.value = URL.createObjectURL(blob)
          emit('recording-complete', blob)

          // Stop all tracks
          stream.getTracks().forEach(track => track.stop())
        }

        mediaRecorder.value.start()
        isRecording.value = true

        // Start timer
        recordingInterval.value = setInterval(() => {
          recordingTime.value++
        }, 1000)
      } catch (error) {
        console.error('Error accessing microphone:', error)
        alert('Could not access microphone. Please check permissions.')
      }
    }

    const stopRecording = () => {
      if (mediaRecorder.value && isRecording.value) {
        mediaRecorder.value.stop()
        isRecording.value = false

        if (recordingInterval.value) {
          clearInterval(recordingInterval.value)
          recordingInterval.value = null
        }
      }
    }

    return {
      selectedFile,
      fileName,
      isRecording,
      recordingTime,
      audioPreview,
      handleFileChange,
      toggleRecording,
    }
  },
}
</script>

<style scoped>
.audio-input {
  margin-bottom: 1.5rem;
}

.input-methods {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.upload-section {
  text-align: center;
}

.file-upload-label {
  display: block;
  padding: 2rem;
  border: 2px dashed var(--border);
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s;
  background: var(--background);
}

.file-upload-label:hover {
  border-color: var(--primary-color);
  background: white;
}

.file-upload-label input[type="file"] {
  display: none;
}

.icon {
  font-size: 2rem;
  display: block;
  margin-bottom: 0.5rem;
}

.help-text {
  margin-top: 0.5rem;
  font-size: 0.875rem;
  color: var(--text-secondary);
}

.divider {
  text-align: center;
  color: var(--text-secondary);
  font-weight: 500;
  position: relative;
}

.divider::before,
.divider::after {
  content: '';
  position: absolute;
  top: 50%;
  width: 40%;
  height: 1px;
  background: var(--border);
}

.divider::before {
  left: 0;
}

.divider::after {
  right: 0;
}

.recorder-section {
  text-align: center;
}

.btn-record {
  padding: 1rem 2rem;
  font-size: 1.1rem;
  background: var(--primary-color);
  color: white;
  border: none;
  border-radius: 50px;
  cursor: pointer;
  transition: all 0.3s;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}

.btn-record:hover:not(:disabled) {
  background: var(--primary-hover);
  transform: scale(1.05);
}

.btn-record.recording {
  background: var(--danger-color);
  animation: pulse 1.5s infinite;
}

@keyframes pulse {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.7;
  }
}

.record-icon {
  font-size: 1.5rem;
}

.recording-time {
  margin-top: 0.5rem;
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--danger-color);
}

.audio-preview {
  margin-top: 1.5rem;
  padding-top: 1.5rem;
  border-top: 1px solid var(--border);
}

.audio-preview h3 {
  margin-bottom: 0.75rem;
  font-size: 1rem;
  font-weight: 500;
}

.audio-preview audio {
  width: 100%;
}

@media (max-width: 768px) {
  .file-upload-label {
    padding: 1.5rem;
  }

  .btn-record {
    padding: 0.875rem 1.5rem;
    font-size: 1rem;
  }
}
</style>
