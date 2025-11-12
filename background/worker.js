import fetch from 'node-fetch';
import fs from 'fs';
import { spawn } from 'child_process';

async function getFeedback() {
  const res = await fetch('https://your-convex-deployment/api/query/feedback');
  return res.json();
}

async function fineTune(feedback) {
  const dataset = feedback.map(f => ({ track: f.trackId, event: f.event, duration: f.duration }));
  await fs.promises.writeFile('dataset.json', JSON.stringify(dataset));
  const modelVersion = `v${Date.now()}`;
  const notes = `Auto-tuned on ${feedback.length} feedback records`;
  spawn('ollama', ['create', 'smartflow-' + modelVersion, '-f', 'Modelfile'], { stdio: 'inherit' });
  await fetch('https://your-convex-deployment/api/mutation/models/registerModel', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ version: modelVersion, notes })
  });
}

(async function main() {
  const feedback = await getFeedback();
  if (feedback.length > 0) await fineTune(feedback);
})();

