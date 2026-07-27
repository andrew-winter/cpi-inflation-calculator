from models import *
from fred_rest_adapter import FredRestAdapter
from the_fred_api import *

limit = 10000
series_id = "CPIAUCSL" #"CUUR0000SA0"

fred_api = TheFredApi()
tuples = get_cpi_observations(get_cpi_series(fred_api.get_cpi_response(limit=limit), series_id=series_id))
new_date, new_index = tuples[-1]
old_date, old_index = tuples[-1 * 12 * 60]

print(f"{new_date}: {new_index}")
print(f"{old_date}: {old_index}")

def calculate_buying_power(dollars: int, new_index: float, old_index: float):
    """Calculate the buying power of X dollars for a given month.
    
    Consumer Price Index = 100 * (basket_cost_new / basket_cost_old)
    """
    cpi = 100 * ((dollars * new_index) / (dollars * old_index))
    return cpi

#$100 in July 1966 has the same buying power as $1027.54 in June 2026
dollars = 100
cpi = calculate_buying_power(dollars, new_index, old_index)
output = [
    f"${dollars:.2f} in {years_ago_date.strftime('%B %Y')} ",
    "has the same buying power as ",
    f"${cpi:.2f} in {recent_date.strftime('%B %Y')}"
]
print("".join(output))
