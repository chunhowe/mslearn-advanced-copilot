import json
from os.path import dirname, abspath, join
from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles


current_dir = dirname(abspath(__file__))
wellknown_path = join(current_dir, ".well-known")
historical_data = join(current_dir, "weather.json")

app = FastAPI()
app.mount("/.well-known", StaticFiles(directory=wellknown_path), name="static")


# load historical json data and serialize it:
with open(historical_data, "r") as f:
    data = json.load(f)

@app.get('/')
def root():
    """
    Allows to open the API documentation in the browser directly instead of
    requiring to open the /docs path.
    """
    return RedirectResponse(url='/docs', status_code=301)


@app.get('/countries')
def countries() -> list[str]:
    """Return the countries available in the historical weather data."""
    return list(data.keys())


@app.get('/countries/{country}')
def cities(country: str) -> list[str]:
    """Return the cities available for a country."""
    country_data = data.get(country)
    if country_data is None:
        raise HTTPException(status_code=404, detail="Country not found")
    return list(country_data.keys())


@app.get('/countries/{country}/{city}/{month}')
def monthly_average(country: str, city: str, month: str) -> dict[str, int]:
    """Return the historical high and low for a city and month."""
    country_data = data.get(country)
    if country_data is None:
        raise HTTPException(status_code=404, detail="Country not found")

    city_data = country_data.get(city)
    if city_data is None:
        raise HTTPException(status_code=404, detail="City not found")

    monthly_data = city_data.get(month)
    if monthly_data is None:
        raise HTTPException(status_code=404, detail="Month not found")
    return monthly_data

# Generate the OpenAPI schema:
openapi_schema = app.openapi()
with open(join(wellknown_path, "openapi.json"), "w") as f:
    json.dump(openapi_schema, f)