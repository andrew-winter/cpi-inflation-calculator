import os
import requests
from json import JSONDecodeError
from models import FredResponse
# TODO: typing imports

class FredRestAdapter:
    def __init__(self, version: str = "v2"):
        """Collect Consumer Price Index data using the FRED API.
        
        More info: https://fred.stlouisfed.org/docs/api/fred/overview.html
        """
        self.url = "https://api.stlouisfed.org/fred/" + version
        self._api_key = os.environ.get("FRED_CONSUMER_PRICE_INDEX_API_KEY")
    
    def get(self, release_id: int = 5, limit: int = 5) -> FredResponse:
        """Request a FRED API endpoint using release_id.
        
        TODO: Make this more descriptive...
        """
        endpoint = self.url + "/release/observations?release_id="
        endpoint += f"{release_id}&format=json&limit={limit}"
        headers = {"Authorization": f"Bearer {self._api_key}"}
        
        try:
            response = requests.get(endpoint, headers=headers)
        except requests.exceptions.RequestException as e:
            # TODO: Raise a custom exception
            #raise FredRestAdapterException("Request failed") from e
            pass
        
        try:
            # Always use JSON (over XML)
            response_data = response.json()
        except (ValueError, JSONDecodeError) as e:
            raise RestAdapterException("Bad JSON in response") from e
        
        if response.ok:
            return response_data
        # TODO: Raise a generic exception

if __name__ == "__main__":
    rest_adapter = FredRestAdapter()
    response = rest_adapter.get(release_id=10, limit=10)
    cpi = FredSeries(**response)
