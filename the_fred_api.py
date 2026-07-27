from models import *
from fred_rest_adapter import FredRestAdapter

class TheFredApi:
    def __init__(self):
        """High-level endpoint abstraction
        
        TODO: Be more descriptive...
        """
        self._rest_adapter = FredRestAdapter(version="v2")
    
    def get_cpi_response(self, limit: int = 10) -> FredResponse:
        """Abstraction to get FredResponse
        
        Consumer Price Index is release id 10
        TODO: Be more descriptive...
        """
        response = self._rest_adapter.get(release_id=10, limit=limit)
        return FredResponse(**response)


def get_cpi_series(fred_response, series_id: str = "CPIAUCSL") -> FredSeries:
        """Abstraction to convert FredResponse to FredSeries.
        
        """
        for s in fred_response.series:
            if s.get("series_id") == series_id:
                return FredSeries(**s)


def get_cpi_observations(fred_series) -> List:
    """Abstraction to convert FredSeries to list of tuples.
    
    """
    observations = []
    for o in fred_series.observations:
        row = FredObservation(**o)
        observations.append((row.date, row.value))
    return observations

if __name__ == "__main__":
    fred_api = TheFredApi()
    cpi_response = fred_api.get_cpi_response(limit=10000)
    cpi_series = get_cpi_series(cpi_response, series_id="CPIAUCSL")
    cpi_observations = get_cpi_observations(cpi_series)
