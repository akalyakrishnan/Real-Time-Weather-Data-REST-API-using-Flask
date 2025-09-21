from flask import Blueprint, request, render_template
from app.services.weather_service import get_weather_data

main_bp = Blueprint("main", __name__)

@main_bp.route("/", methods=["GET", "POST"])
def index():
    weather = None
    if request.method == "POST":
        city = request.form.get("city")
        state = request.form.get("state")
        country = request.form.get("country")
        weather = get_weather_data(city, state, country)
    return render_template("index.html", weather=weather)
