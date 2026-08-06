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

- `frontend/` - frontend application
  - `index.html` - app entry page
  - `src/main.ts` - todo app logic
  - `src/style.css` - app styling
  - `package.json` - frontend dependencies and scripts
- `backend/` - backend API server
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
cd frontend
npm install
cd ../backend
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
cd backend
npm run dev
```

### Start the frontend

```bash
cd frontend
npm run dev
```

Then open the frontend URL shown by Vite, typically `http://localhost:5173`.

## Production Build

1. Build the frontend:

```bash
cd frontend
npm run build
```

2. Start the backend in production mode:

```bash
cd backend
NODE_ENV=production npm start
```

3. The backend serves the built frontend from `frontend/dist`.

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
- The backend now exposes a health check at `/health` for deployment verification.

## Deploying the Client to Vercel

1. Sign in to Vercel and import the `frontend/` folder as a new project.
2. Use the default Vite build settings.
3. Ensure `Framework Preset` is set to `Vite` and `Build Command` is `npm run build`.
4. Set the `Output Directory` to `dist` if Vercel does not detect it.
5. Deploy.

If you want API requests to go to Railway, configure the environment variable in Vercel:

- `VITE_API_URL=https://<your-railway-app>.up.railway.app`

Then the frontend will call the deployed server URL.

## Deploying the Server to Railway

1. Sign in to Railway and create a new project.
2. Connect the GitHub repository containing the `backend/` folder, or deploy from the local repo.
3. Set the `Root Directory` to `backend` if Railway detects the workspace root.
4. Add environment variables:

- `PORT=5000`
- `MONGO_URI=mongodb+srv://<username>:<password>@cluster0.cx3enep.mongodb.net/todoDB?retryWrites=true&w=majority`
- `CLIENT_ORIGIN=https://<your-vercel-app>.vercel.app`

5. Deploy the project.

Railway will expose a public URL like `https://<your-railway-app>.up.railway.app`.

## Deploying the Server to Render

1. Create a new Web Service on Render.
2. Connect this repository and set the root directory to `backend`.
3. Set the build command to `npm install`.
4. Set the start command to `node server.js`.
5. Add the same environment variables as above.

## Quick Deployment Checklist

- Frontend build succeeds with `npm run build`.
- Backend starts with `npm start`.
- MongoDB URI is valid and reachable.
- Vercel frontend uses `VITE_API_URL` pointing to the deployed backend URL.

## Connecting Vercel and Railway

- Use the Railway URL as `VITE_API_URL` in Vercel.
- Example in Vercel Environment Variables:
  - `VITE_API_URL=https://<your-railway-app>.up.railway.app`

This ensures the frontend talks to the backend in production.

## Troubleshooting Deployment

- If the client page loads but todos fail, check the browser console for CORS or API URL errors.
- If Railway fails to connect to MongoDB, verify Atlas network access and credentials.
- If Vercel fails to build, confirm `package.json` scripts and `vercel.json` config.

## Troubleshooting

- If the frontend cannot load todos, confirm the backend is running and the API URL is reachable.
- If MongoDB fails to connect, verify the URI and database credentials.
- Use browser dev tools and server logs for debugging.

## License

This project is provided as a simple example and has no specific license.
