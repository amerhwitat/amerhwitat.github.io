#!/usr/bin/env python3
import json
from pathlib import Path

root=Path(".")
html=(root/"index.html").read_text(encoding="utf-8")
js=(root/"smart-assistant.js").read_text(encoding="utf-8")
css=(root/"smart-assistant.css").read_text(encoding="utf-8")
worker=(root/"workers/media-api/index.js").read_text(encoding="utf-8")
config=(root/"media-config.js").read_text(encoding="utf-8")
db=json.loads((root/"assets/ai/knowledge_database.json").read_text(encoding="utf-8"))
model=json.loads((root/"assets/ai/trained-knowledge-rnn.json").read_text(encoding="utf-8"))
assert len(db.get("entries",[])) >= 40, "knowledge corpus unexpectedly small"
assert model.get("schema") == "CHIMERA-CHAR-RNN-LM-1", "unexpected RNN checkpoint schema"
v=len(model["vocabulary"]); h=model["hidden_size"]
assert len(model["Wxh"])==h and all(len(row)==v for row in model["Wxh"])
assert len(model["Whh"])==h and all(len(row)==h for row in model["Whh"])
assert len(model["Why"])==v and all(len(row)==h for row in model["Why"])
assert len(model["bh"])==h and len(model["by"])==v
for marker in ['id="workspace"','id="assistant"','id="media-studio"','/smart-assistant.js','/smart-assistant.css']:
    assert marker in html, f"missing homepage integration: {marker}"
for marker in ["assistant-form","assistant-question","assistant-stop","assistant-continue","assistant-abort","assistant-export","assistant-clear","assistant-speak","assistant-stop-speech","media-form","media-kind","media-prompt","media-output","media-stop","media-status"]:
    assert f'id="{marker}"' in html, f"missing UI control {marker}"
for marker in ["AbortController","sessionStorage","wikipedia.org/w/api.php","speechSynthesis","AMER_MEDIA_CONFIG","trained-knowledge-rnn.json"]:
    assert marker in js, f"missing assistant capability {marker}"
assert "localStorage" not in js, "chat data must remain temporary"
assert "queue.fal.run" in worker and "env.FAL_KEY" in worker
assert "Authorization" in worker and "Access-Control-Allow-Origin" in worker
assert "endpoint" in config and "FAL_KEY" not in config
assert css.count("{")==css.count("}"), "unbalanced assistant CSS"
assert "api_key" not in js.lower(), "API credentials must not be exposed"
assert "fal_key" not in js.lower(), "provider secret name must not be exposed in browser code"
assert "FAL_KEY" not in config, "provider secret must not be exposed in frontend config"
print(f"Smart assistant contract: PASS ({len(db['entries'])} records, {v}-char RNN vocabulary, hidden={h})")
