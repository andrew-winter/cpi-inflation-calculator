from typing import List
from typing import Dict
import datetime


class FredResponse:
    def __init__(
        self,
        has_more: bool,
        next_cursor: str,
        release: Dict,
        series: List[Dict]
    ):
        """Store a basic response from the FRED API.
        
        TODO: Consider even simpler class to consider statuses/warnings...
        """
        self.has_more = has_more
        self.next_cursor = next_cursor
        self.release = release
        self.series = series


class FredSeries:
    def __init__(
        self,
        series_id: str,  # Mandatory
        title: str = "",
        frequency: str = "",
        units: str = "",
        seasonal_adjustment: str = "",
        last_updated: str = "",
        copyright_id: str = "",
        notes: str = "",
        observations: List[Dict] = [],
        **kwargs
    ):
        """Store a series from the FRED API.
        
        TODO: Define series...
        """
        self.series_id = series_id
        self.title = title
        self.frequency = frequency
        self.units = units
        self.seasonal_adjustment = seasonal_adjustment
        self.last_updated = datetime.datetime.strptime(last_updated, "%Y-%m-%dT%H:%M:%Sz")
        self.copyright_id = copyright_id
        self.notes = notes
        self.observations = observations
        self.__dict__.update(kwargs)


class FredObservation:
    def __init__(self, date: str = "", value: str = ""):
        """Store an observation from the FRED API.
        
        TODO: Be more descriptive...
        """
        self.date = datetime.datetime.strptime(date, "%Y-%m-%d").date()
        # TODO: Double check meaning of period
        if value in ("", "."):
            value = 0
        self.value = float(value)

