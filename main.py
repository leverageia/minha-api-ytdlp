from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import yt_dlp

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/info")
def get_info(url: str):
    try:
        opts = {"quiet": True, "skip_download": True}
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                "titulo": info.get("title"),
                "duracao_segundos": info.get("duration"),
                "thumbnail": info.get("thumbnail"),
                "link_direto": info.get("url")
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
