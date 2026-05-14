"""from flask import Flask, render_template, request

import json

import urllib.request

from urllib.parse import quote

app=Flask(__name__)

API_KEY="6105a3fdb30647448d7160143261405"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/getweather",methods=["POST"])
def weather():
    
    location=request.form.get("city","").strip()

    if not location:
        return render_template(
            "index.html",
            error="Please enter a city name."
        )
    
    try:
        weather_url=(
            f"https://api.weatherapi.com/v1/current.json"
            f"?key={API_KEY}&q={location}"
        )

        #SSL-safe request
        response=requests.get(weather_url)

        weather_data=response.json()

        #cheak API error

        if "error" in weather_data:
            return render_template(
                "index_html",
                error=weather_data["error"]["message"]
            )
        
        data = {
            "location":
            weather_data["location"]["name"],

            "country":
            weather_data["location"]["country"],

            "temp":
            weather_data["location"]["temp_c"],

            "condition":
            weather_data["location"]["condition"]["text"],

            "icon":
            weather_data["current"]["condition"]["icon"]
        }

        return render_template(
            "index.html",
            data=data
        )
    except Exception as e: 
        return render_template(
            "index.html",
            error=str(e)
        )
    
if __name__ =="__main__":

    app.run(debug=True,port=6767,host="0.0.0.0")

        """
