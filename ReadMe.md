# Todo App

A simple full-stack todo list project with a Vite-based frontend and Express/MongoDB backend.

## Project Overview

- **Frontend:** Vite + TypeScript + plain DOM
- **Backend:** Express + Node.js + MongoDB + Mongoose
- **Data storage:** MongoDB database for todos
- **Features:**
  - Add todo items
  - Mark todos complete / incomplete
  - Delete todos
  - Persist todos in MongoDB
  - Ready for deployment with a production build

## Folder Structure

- `client/` - frontend application
  - `index.html` - app entry page
  - `src/main.ts` - todo app logic
  - `src/style.css` - app styling
  - `package.json` - frontend dependencies and scripts
- `server/` - backend API server
  - `server.js` - Express API and production static serving
  - `models/Todo.js` - Mongoose todo model
  - `config/db.js` - MongoDB connection helper
  - `package.json` - backend dependencies and scripts
  - `.env` - environment variables for the server

## Requirements

- Node.js 18+ recommended
- npm
- MongoDB running locally or a MongoDB connection URI

## Setup

1. Clone or copy the repository.
2. Install dependencies for both projects:

```bash
cd client
npm install
cd ../server
npm install
```

3. Configure the backend environment:

- In `server/.env`, set a valid MongoDB connection string:

```env
PORT=5000
MONGO_URI=mongodb+srv://<username>:<password>@cluster0.cx3enep.mongodb.net/todoDB?retryWrites=true&w=majority
```

- If running MongoDB locally, use a URI like:

```env
MONGO_URI=mongodb://127.0.0.1:27017/todo-app
```

## Running Locally

### Start the backend

```bash
cd server
npm run dev
```

### Start the frontend

```bash
cd client
npm run dev
```

Then open the frontend URL shown by Vite, typically `http://localhost:5173`.

## Production Build

1. Build the frontend:

```bash
cd client
npm run build
```

2. Start the backend in production mode:

```bash
cd server
NODE_ENV=production npm start
```

3. The backend serves the built frontend from `client/dist`.

> On Windows PowerShell, use `setx` or a `.env` loader instead of `NODE_ENV=production`.

## API Endpoints

- `GET /todos` - fetch all todos
- `POST /todos` - create a new todo
  - body: `{ "text": "Buy milk" }`
- `PUT /todos/:id` - update a todo
  - body may include `{ "completed": true }` or `{ "text": "New text" }`
- `DELETE /todos/:id` - delete a todo

## Deploy Notes

- Make sure `MONGO_URI` is configured in the deployment environment.
- Build the frontend before starting the server in production.
- Some hosts support serving the client and server from the same codebase.

## Troubleshooting

- If the frontend cannot load todos, confirm the backend is running and the API URL is reachable.
- If MongoDB fails to connect, verify the URI and database credentials.
- Use browser dev tools and server logs for debugging.

## License

This project is provided as a simple example and has no specific license.
