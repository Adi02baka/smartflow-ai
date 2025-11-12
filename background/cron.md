### To schedule automatic retraining
Use `cron` or `n8n`:

```bash
0 2 * * * /usr/bin/node /path/to/background/worker.js >> /path/to/logs/smartflow-train.log 2>&1
```
Runs daily at 2AM. Fetches latest feedback from Convex, retrains the local Ollama model, and registers the new version automatically.

