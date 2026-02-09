import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from foldset_fastapi import FoldsetMiddleware, FoldsetOptions

app = FastAPI()

app.add_middleware(
    FoldsetMiddleware,
    options=FoldsetOptions(api_key=os.environ.get("FOLDSET_API_KEY", "")),
)


@app.get("/", response_class=HTMLResponse)
async def home():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Foldset Test Site</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: #0a0a0a;
            color: #e5e5e5;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .container {
            max-width: 640px;
            padding: 2rem;
            text-align: center;
        }
        h1 {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            color: #fff;
        }
        .subtitle {
            color: #888;
            margin-bottom: 2.5rem;
            font-size: 1.1rem;
        }
        .endpoints {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            text-align: left;
        }
        .endpoint {
            background: #161616;
            border: 1px solid #262626;
            border-radius: 12px;
            padding: 1.25rem;
            transition: border-color 0.2s;
        }
        .endpoint:hover { border-color: #444; }
        .method {
            display: inline-block;
            font-size: 0.75rem;
            font-weight: 600;
            padding: 0.2rem 0.5rem;
            border-radius: 4px;
            margin-right: 0.5rem;
        }
        .get { background: #0d3320; color: #4ade80; }
        .post { background: #332d0d; color: #facc15; }
        .path {
            font-family: 'SF Mono', 'Fira Code', monospace;
            font-size: 0.95rem;
            color: #fff;
        }
        .desc {
            margin-top: 0.5rem;
            font-size: 0.875rem;
            color: #888;
        }
        a { color: inherit; text-decoration: none; }
        .try-btn {
            display: inline-block;
            margin-top: 0.75rem;
            font-size: 0.8rem;
            color: #60a5fa;
            cursor: pointer;
        }
        .try-btn:hover { text-decoration: underline; }
        pre {
            display: none;
            background: #0d0d0d;
            border: 1px solid #262626;
            border-radius: 8px;
            padding: 1rem;
            margin-top: 0.75rem;
            font-size: 0.8rem;
            overflow-x: auto;
            color: #a3a3a3;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Foldset Test</h1>
        <p class="subtitle">A simple FastAPI site with Foldset payment gating</p>
        <div class="endpoints">
            <div class="endpoint">
                <span class="method get">GET</span>
                <span class="path">/</span>
                <p class="desc">This page &mdash; always free.</p>
            </div>
            <a href="/api/hello">
                <div class="endpoint">
                    <span class="method get">GET</span>
                    <span class="path">/api/hello</span>
                    <p class="desc">Returns a JSON greeting. Gate this route in the Foldset dashboard to test payments.</p>
                </div>
            </a>
            <a href="/api/data">
                <div class="endpoint">
                    <span class="method get">GET</span>
                    <span class="path">/api/data</span>
                    <p class="desc">Returns sample data. Another route you can gate for testing.</p>
                </div>
            </a>
            <div class="endpoint">
                <span class="method post">POST</span>
                <span class="path">/api/echo</span>
                <p class="desc">Echoes back whatever JSON body you send it.</p>
                <span class="try-btn" onclick="tryEcho(this)">Try it</span>
                <pre id="echo-result"></pre>
            </div>
        </div>
    </div>
    <script>
        async function tryEcho(el) {
            const pre = el.nextElementSibling;
            pre.style.display = 'block';
            pre.textContent = 'Loading...';
            try {
                const res = await fetch('/api/echo', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: "Hello from the browser!", ts: new Date().toISOString() })
                });
                const data = await res.json();
                pre.textContent = JSON.stringify(data, null, 2);
            } catch (e) {
                pre.textContent = 'Error: ' + e.message;
            }
        }
    </script>
</body>
</html>
"""


@app.get("/api/hello")
async def hello():
    return {"message": "Hello from Foldset-gated FastAPI!", "status": "ok"}


@app.get("/api/data")
async def data():
    return {
        "items": [
            {"id": 1, "name": "Widget A", "price": 9.99},
            {"id": 2, "name": "Widget B", "price": 19.99},
            {"id": 3, "name": "Widget C", "price": 29.99},
        ]
    }


@app.post("/api/echo")
async def echo(body: dict):
    return {"echo": body}
