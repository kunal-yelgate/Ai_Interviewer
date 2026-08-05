import './style.css';
import axios from 'axios';

type Todo = {
  _id: string;
  text: string;
  completed: boolean;
  createdAt: string;
};

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:5000';
const api = axios.create({ baseURL: API_BASE });

const app = document.querySelector<HTMLDivElement>('#app');
if (!app) throw new Error('App root element not found');

app.innerHTML = `
  <main class="app-shell">
    <section class="hero">
      <div>
        <p class="eyebrow">Simple Todo App</p>
        <h1>Track your tasks</h1>
        <p class="lead">Add, complete, and remove todos with a backend database.</p>
      </div>
      <div class="status-bar" id="status-bar">Loading todos...</div>
    </section>

    <form id="todo-form" class="todo-form">
      <input id="new-todo" class="todo-input" type="text" placeholder="What do you want to do today?" />
      <button type="submit" class="button primary">Add todo</button>
    </form>

    <div id="todo-list" class="todo-list"></div>
  </main>
`;

const form = document.querySelector<HTMLFormElement>('#todo-form');
const input = document.querySelector<HTMLInputElement>('#new-todo');
const todoList = document.querySelector<HTMLDivElement>('#todo-list');
const statusBar = document.querySelector<HTMLDivElement>('#status-bar');

if (!form || !input || !todoList || !statusBar) {
  throw new Error('Missing required UI elements');
}

const todoListEl = todoList;
const statusBarEl = statusBar;

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const text = input.value.trim();
  if (!text) {
    setStatus('Please add a todo before submitting');
    return;
  }
  await createTodo(text);
  input.value = '';
});

async function fetchTodos() {
  setStatus('Loading todos...');
  try {
    const response = await api.get<Todo[]>('/todos');
    renderTodos(response.data);
    setStatus('Your todo list is ready');
  } catch (error) {
    console.error(error);
    setStatus('Unable to load todos. Is the server running?');
  }
}

function setStatus(message: string) {
  statusBarEl.textContent = message;
}

function renderTodos(todos: Todo[]) {
  if (!todos.length) {
    todoListEl.innerHTML = '<div class="empty-state">No todos yet — add one above.</div>';
    return;
  }

  todoListEl.innerHTML = '';

  todos.forEach((todo) => {
    const card = document.createElement('div');
    card.className = 'todo-item';

    const checkbox = document.createElement('input');
    checkbox.type = 'checkbox';
    checkbox.checked = todo.completed;
    checkbox.className = 'todo-checkbox';
    checkbox.addEventListener('change', () => toggleTodo(todo));

    const text = document.createElement('span');
    text.className = 'todo-text';
    text.textContent = todo.text;
    if (todo.completed) {
      text.classList.add('completed');
    }

    const actions = document.createElement('div');
    actions.className = 'todo-actions';

    const deleteButton = document.createElement('button');
    deleteButton.type = 'button';
    deleteButton.className = 'button secondary';
    deleteButton.textContent = 'Delete';
    deleteButton.addEventListener('click', () => deleteTodo(todo._id));

    actions.append(deleteButton);
    card.append(checkbox, text, actions);
    todoListEl.append(card);
  });
}

async function createTodo(text: string) {
  setStatus('Saving todo...');
  try {
    await api.post('/todos', { text });
    await fetchTodos();
  } catch (error) {
    console.error(error);
    setStatus('Could not save todo. Try again.');
  }
}

async function toggleTodo(todo: Todo) {
  setStatus('Updating todo...');
  try {
    await api.put(`/todos/${todo._id}`, { completed: !todo.completed });
    await fetchTodos();
  } catch (error) {
    console.error(error);
    setStatus('Could not update todo. Try again.');
  }
}

async function deleteTodo(id: string) {
  setStatus('Deleting todo...');
  try {
    await api.delete(`/todos/${id}`);
    await fetchTodos();
  } catch (error) {
    console.error(error);
    setStatus('Could not delete todo. Try again.');
  }
}

fetchTodos();
