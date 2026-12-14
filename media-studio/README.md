# Website Smart Assistant and Media Studio

The browser assistant loads the reviewed JSON knowledge database and the small trained character-level RNN checkpoint from `/assets/ai/`. It performs lexical retrieval and uses the RNN next-character likelihood only as a small ranking tie-breaker. It does not generate free-form answers from the checkpoint; it displays retrieved source summaries and public search results separately.

Live web search currently uses the public Wikipedia MediaWiki search API. Google and Bing links are provided for broader searches. A general-web search provider can be added behind a secure server-side proxy.

Chat history is held in sessionStorage for the current tab only. It is not uploaded. Users can export it as a JSON file or clear it. Closing the tab clears the temporary session.

Stop aborts an in-flight request and pauses at the current stage. Continue resumes the stage. Abort cancels the request without saving a completed answer.

## Media provider adapter

Set a runtime config only after deploying a secure backend:
```js
window.AMER_MEDIA_CONFIG = { endpoint: "https://YOUR-SECURE-BACKEND.example/api/generate" };
```
POST body: `{"kind":"audio|video","prompt":"...","site":"amerhwitat.github.io"}`
Expected JSON response: `{"url":"https://cdn.example/file.mp4","model":"provider/model"}`.

The backend must authenticate and rate-limit callers, validate inputs and returned media URLs, and keep fal/provider credentials server-side. GitHub Pages cannot host this backend. Browser speech synthesis is available for reading answers aloud; downloadable generated audio/video requires the endpoint.
