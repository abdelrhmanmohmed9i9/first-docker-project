from flask import Flask
import redis
import os
from datetime import datetime

app = Flask(__name__)

redis_host = os.environ.get("REDIS_HOST", "redis")
r = redis.Redis(host=redis_host, port=6379)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Docker Visit Counter</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #f0f2f5;
            color: #1a1a2e;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }}

        header {{
            background: #1a1a2e;
            color: white;
            padding: 18px 40px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            box-shadow: 0 2px 8px rgba(0,0,0,0.2);
        }}

        header h1 {{
            font-size: 1.3rem;
            font-weight: 600;
            letter-spacing: 1px;
            text-transform: uppercase;
        }}

        header span {{
            font-size: 0.8rem;
            color: #a0aec0;
        }}

        main {{
            flex: 1;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 40px 20px;
        }}

        .dashboard {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 24px;
            width: 100%;
            max-width: 900px;
        }}

        .card {{
            background: white;
            border-radius: 12px;
            padding: 32px;
            box-shadow: 0 2px 12px rgba(0,0,0,0.07);
            border-top: 4px solid #2b6cb0;
        }}

        .card.accent {{ border-top-color: #2f855a; }}
        .card.warning {{ border-top-color: #c05621; }}

        .card-label {{
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            color: #718096;
            margin-bottom: 12px;
        }}

        .card-value {{
            font-size: 3rem;
            font-weight: 700;
            color: #1a1a2e;
            line-height: 1;
            margin-bottom: 8px;
        }}

        .card-sub {{
            font-size: 0.85rem;
            color: #a0aec0;
        }}

        .status-dot {{
            display: inline-block;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #48bb78;
            margin-right: 6px;
            animation: pulse 2s infinite;
        }}

        @keyframes pulse {{
            0%, 100% {{ opacity: 1; }}
            50% {{ opacity: 0.4; }}
        }}

        .actions {{
            margin-top: 32px;
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
        }}

        .btn {{
            padding: 10px 24px;
            border-radius: 6px;
            font-size: 0.85rem;
            font-weight: 600;
            text-decoration: none;
            letter-spacing: 0.5px;
            transition: opacity 0.2s;
            cursor: pointer;
        }}

        .btn:hover {{ opacity: 0.85; }}

        .btn-primary {{
            background: #2b6cb0;
            color: white;
        }}

        .btn-danger {{
            background: #fff;
            color: #c53030;
            border: 2px solid #c53030;
        }}

        footer {{
            text-align: center;
            padding: 20px;
            font-size: 0.78rem;
            color: #a0aec0;
            background: white;
            border-top: 1px solid #e2e8f0;
        }}
    </style>
</head>
<body>

<header>
    <h1>🐳 Docker Analytics</h1>
    <span>Visit Counter Dashboard</span>
</header>

<main>
    <div>
        <div class="dashboard">
            <div class="card">
                <div class="card-label">Total Visits</div>
                <div class="card-value">{count}</div>
                <div class="card-sub">Since last reset</div>
            </div>

            <div class="card accent">
                <div class="card-label">Redis Status</div>
                <div class="card-value" style="font-size:1.4rem; padding-top:8px;">
                    <span class="status-dot"></span>Connected
                </div>
                <div class="card-sub">Host: {redis_host}</div>
            </div>

            <div class="card warning">
                <div class="card-label">Last Visit</div>
                <div class="card-value" style="font-size:1.2rem; padding-top:8px;">{time}</div>
                <div class="card-sub">Server time (UTC)</div>
            </div>
        </div>

        <div class="actions">
            <a href="/" class="btn btn-primary">🔄 Refresh</a>
            <a href="/reset" class="btn btn-danger">⚠ Reset Counter</a>
        </div>
    </div>
</main>

<footer>
    Powered by Flask + Redis · Containerized with Docker
</footer>

</body>
</html>
"""

@app.route("/")
def index():
    count = r.incr("visits")
    return HTML_TEMPLATE.format(
        count=count,
        redis_host=redis_host,
        time=datetime.utcnow().strftime("%H:%M:%S")
    )

@app.route("/reset")
def reset():
    r.set("visits", 0)
    return HTML_TEMPLATE.format(
        count=0,
        redis_host=redis_host,
        time=datetime.utcnow().strftime("%H:%M:%S")
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
