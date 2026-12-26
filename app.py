import os
import uuid
from flask import Flask, request, send_file, render_template_string
import yt_dlp

app = Flask(__name__)
DOWNLOAD_DIR = "/tmp/downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>YT Downloader created by Sachin Gawade</title>
  <style>
    body { font-family: sans-serif; max-width: 600px; margin: 60px auto; padding: 0 20px; }
    input, select, button { padding: 10px; font-size: 16px; margin-top: 10px; }
    input { width: 100%; box-sizing: border-box; }
  </style>
</head>
<body>
  <h2>YouTube Video & Audio Downloader Created by Sachin Gawade</h2>
  <form method="post" action="/download">
    <input type="text" name="url" placeholder="Paste YouTube URL here" required>
    <select name="format">
      <option value="mp3">MP3 (Audio - 192kbps)</option>
      <option value="mp4">MP4 (Best Video + Audio)</option>
    </select>
    <button type="submit">Download</button>
  </form>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML)

@app.route("/download", methods=["POST"])
def download():
    url = request.form.get("url", "").strip()
    fmt = request.form.get("format", "mp3")
    job_id = str(uuid.uuid4())[:8]
    out_tmpl = os.path.join(DOWNLOAD_DIR, f"{job_id}_%(title)s.%(ext)s")

    ydl_opts = {
        "outtmpl": out_tmpl,
        "noplaylist": True,
        "quiet": True,
    }

    # Optional: Use cookies.txt if mounted into the container
    if os.path.exists("/app/cookies.txt"):
        ydl_opts["cookiefile"] = "/app/cookies.txt"

    if fmt == "mp3":
        ydl_opts.update({
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        })
    else:
        ydl_opts.update({
            "format": "bv*+ba/b",
            "merge_output_format": "mp4",
        })

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
        if fmt == "mp3":
            filename = os.path.splitext(filename)[0] + ".mp3"
        elif not filename.endswith(".mp4"):
            filename = os.path.splitext(filename)[0] + ".mp4"

    return send_file(filename, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

