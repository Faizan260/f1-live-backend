from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import fastf1
import requests
import os

app = FastAPI()

# This lets your website talk to our robot safely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
)

# Setup a little folder for F1 data
if not os.path.exists('cache'):
    os.makedirs('cache')
fastf1.Cache.enable_cache('cache')

@app.get("/")
def home():
    return {"message": "Omg hi! Bhavika's F1 API is running! ✨"}

@app.get("/api/standings")
def get_standings():
    response = requests.get("[https://ergast.com/api/f1/current/driverStandings.json](https://ergast.com/api/f1/current/driverStandings.json)")
    data = response.json()
    
    drivers = []
    for driver in data['MRData']['StandingsTable']['StandingsLists']['DriverStandings']:
        drivers.append({
            "position": driver['position'],
            "points": driver['points'],
            "name": f"{driver['Driver']['givenName']}. {driver['Driver']['familyName']}",
            "team": driver['Constructors']['name'],
            "code": driver['Driver'].get('code', 'UNK')
        })
    return {"drivers": drivers[:10]}

@app.get("/api/news")
def get_news():
    # LOOK HERE! Replace the text below with your actual NewsAPI key inside the quotes
    NEWS_API_KEY = "bfadfe239ea2418ab7050290fca85eea" 
    
    url = f"[https://newsapi.org/v2/everything?q=Formula+1&language=en&sortBy=publishedAt&apiKey=](https://newsapi.org/v2/everything?q=Formula+1&language=en&sortBy=publishedAt&apiKey=){NEWS_API_KEY}"
    res = requests.get(url).json()
    articles = [{"title": a["title"], "description": a["description"]} for a in res.get("articles", [])[:4]]
    return {"news": articles}
