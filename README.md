# Clipora AI — Starter

Dark premium Next.js UI for an AI video clipping product, designed for Vercel + a separate Python worker.

## What's included
- Responsive landing page and URL submission UI
- Vercel API route that securely forwards jobs to a separate worker
- Python FastAPI worker scaffold with Hugging Face chat integration helper
- Explicit honest error states: the starter does **not** claim to render clips until ingestion and FFmpeg pipeline are implemented

## Deploy frontend to Vercel
1. Push this folder to a GitHub repository.
2. Import the repository into Vercel.
3. Framework: Next.js. Build command: `npm run build`.
4. Add `WORKER_URL` and `WORKER_SECRET` after deploying the worker.
5. Add Hugging Face secrets only to the worker environment, never to `NEXT_PUBLIC_*`.

## Run locally
```bash
npm install
npm run dev
```

## Worker
Build and deploy `worker/` as a Docker service that supports persistent/background processing. Set `HF_TOKEN`, `HF_ASR_MODEL`, `HF_CHAT_MODEL`, and `WORKER_SECRET`.

## Important MVP limitations
- The current worker deliberately does not download arbitrary URLs or render video yet.
- It accepts only direct video-file URL shapes, then returns a clear 501 until an authorized ingestion and FFmpeg pipeline is configured.
- Social platform page URLs are not direct media URLs and are not supported by this starter.
- Viral score should be described as an estimate based on content signals, not a guarantee of views or virality.
- Add SSRF protections, domain allowlists, file size limits, timeouts, MIME verification, job queue, storage, cleanup, and rate limiting before public launch.
