import React from 'react';
import ReactDOM from 'react-dom/client';
import { ConvexProvider, ConvexReactClient } from 'convex/react';
import './index.css';
import App from './App';
import reportWebVitals from './reportWebVitals';

// Initialize Convex client - will use environment variable
// Note: ConvexProvider is only needed if using Convex hooks
// For now, we'll conditionally wrap only if URL is provided
const convexUrl = process.env.REACT_APP_CONVEX_URL;

const root = ReactDOM.createRoot(document.getElementById('root'));

// If Convex URL is configured, wrap with ConvexProvider
// Otherwise, render App directly (for Spotify playlist features)
if (convexUrl) {
  const convex = new ConvexReactClient(convexUrl);
  root.render(
    <React.StrictMode>
      <ConvexProvider client={convex}>
        <App />
      </ConvexProvider>
    </React.StrictMode>
  );
} else {
  // Render without ConvexProvider for now
  // Convex features will need the URL to be set
  root.render(
    <React.StrictMode>
      <App />
    </React.StrictMode>
  );
}

// If you want to start measuring performance in your app, pass a function
// to log results (for example: reportWebVitals(console.log))
// or send to an analytics endpoint. Learn more: https://bit.ly/CRA-vitals
reportWebVitals();
