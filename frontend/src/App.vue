<template>
  <div id="app">
    <h1>Kaffee-Verkauf Chatbot</h1>
    <div class="chat-container">
      <div class="messages">
        <div v-for="msg in messages" :key="msg.id" :class="['message', msg.role]">
          <div class="bubble">{{ msg.content }}</div>
        </div>
      </div>
      <div class="chat-input">
        <input v-model="userInput" @keyup.enter="sendMessage" placeholder="Was willst du wissen?" />
        <button @click="sendMessage">Send</button>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      messages: [],
      userInput: '',
    };
  },
  methods: {
    async sendMessage() {
      if (this.userInput.trim() === '') return;
      const userMessage = { id: Date.now(), role: 'user', content: this.userInput };
      this.messages.push(userMessage);
      this.userInput = '';

      try {
        const response = await axios.post('http://localhost:5000/chat', {
          message: userMessage.content,
        });
        const botMessage = {
          id: Date.now() + 1,
          role: 'assistant',
          content: response.data.response,
        };
        this.messages.push(botMessage);
      } catch (error) {
        console.error('Error sending message:', error);
        const errorMessage = {
          id: Date.now() + 1,
          role: 'assistant',
          content: 'Sorry, something went wrong. Please try again.',
        };
        this.messages.push(errorMessage);
      }
    },
  },
};
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
  margin-top: 60px;
}
.chat-container {
  max-width: 600px;
  margin: 0 auto;
  border: 1px solid #ccc;
  border-radius: 8px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  height: 70vh;
}
.messages {
  flex-grow: 1;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  padding: 8px;
}
.message {
  display: flex;
  margin-bottom: 8px;
}
.user {
  justify-content: flex-end;
}
.assistant {
  justify-content: flex-start;
}
.bubble {
  max-width: 70%;
  padding: 12px;
  border-radius: 16px;
  word-wrap: break-word;
}
.user .bubble {
  background-color: #007bff;
  color: white;
}
.assistant .bubble {
  background-color: #f1f0f0;
  color: #2c3e50;
}
.chat-input {
  display: flex;
  padding-top: 16px;
  border-top: 1px solid #ccc;
}
.chat-input input {
  flex-grow: 1;
  border: 1px solid #ccc;
  border-radius: 4px;
  padding: 8px;
  font-size: 16px;
}
.chat-input button {
  margin-left: 8px;
  border: none;
  background-color: #007bff;
  color: white;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
}
</style>
