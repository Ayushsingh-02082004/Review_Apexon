from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from Service.WeatherService import WeatherService



router = APIRouter()

Weather_service = WeatherService()

@router.get("/data")
def get_daily_data():
    return Weather_service.get_all_data()

@router.get("/stats")
def get_temperature_stats():
    return Weather_service.get_stats()

@router.get("/plot")
def get_temperature_plot():
    buffer = Weather_service.generate_plot()
    return StreamingResponse(buffer , media_type="image/png")