# Website Smart Assistant and Media Studio

The browser assistant loads the reviewed JSON knowledge database and a small trained character-level RNN checkpoint. It performs lexical retrieval and uses RNN next-character likelihood only as a small ranking tie-breaker. It does not generate free-form natural-language answers from these weights; it displays retrieved source summaries and public search results separately.

Live search currently uses the public Wikipedia MediaWiki search API, with Google and Bing links for broader discovery.

## Chat history and controls

Chat history is held in browser sessionStorage for the current tab. It is not uploaded. Users can export the session as JSON or clear it. Closing the tab clears the temporary session. Stop pauses the current stage; Continue resumes; Abort cancels without recording a completed answer. Stop waiting in the media studio stops browser polling but does not cancel a remote job.

## Deploy the media API

GitHub Pages serves static files only. The audio/video UI uses the separate Cloudflare Worker in workers/media-api.

1. Install Wrangler and authenticate to the Cloudflare account that will host the Worker.
2. From workers/media-api, run `npx wrangler secret put FAL_KEY` and provide a fal API key with model submission and read permissions. Never commit the key.
3. Deploy with `npx wrangler deploy`.
4. Copy the deployed Worker URL ending in `/api/generate` into `window.AMER_MEDIA_CONFIG.endpoint` in media-config.js.
5. Push the config update to main so Pages publishes it.
6. Add Cloudflare rate limiting and usage monitoring to /api/generate. The Worker validates the portfolio origin, prompt bounds and fixed model IDs; CORS is not authentication.

Models:
- Video: `minimax/h3-max/text-to-video` (5 seconds, 768P, 16:9 default).
- Audio: `fal-ai/minimax/speech-2.8-hd` (text-to-speech).

The Worker keeps provider credentials server-side, submits queue jobs, and proxies status/result reads. The browser displays completed HTTPS media URLs.

## Worker API

- `POST /api/generate`: JSON `{"kind":"audio|video","prompt":"...","site":"amerhwitat.github.io"}`; returns queue handles.
- `GET /api/status?kind=...&status_url=...&response_url=...`: returns queue status or a completed HTTPS media URL.

The Worker validates fal queue URLs against the fixed model path and rejects arbitrary endpoint IDs.

References: [GitHub Pages static-site limitations](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site) · [fal authentication](https://fal.ai/docs/documentation/model-apis/authentication/key-based) · [fal queue API](https://fal.ai/docs/documentation/model-apis/inference/queue)
