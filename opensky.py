import requests
import time
from auth import AuthManager
from config import Config

class FlightService:
    def __init__(self):
        self.config = Config()
        self.auth_manager = AuthManager()
        self.opensky_config = self.config.get_opensky_config()
    
    def get_planes_in_area(self, location_params):
        try:
            url = f"{self.opensky_config['base_url']}/states/all"
            
            headers = {}
            token = self.auth_manager.get_access_token()
            if token:
                headers["Authorization"] = f"Bearer {token}"
            
            response = requests.get(url, params=location_params, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return data.get("states") or []
            else:
                print(f"API Error: {response.status_code} - {response.text}")
                return []
        except Exception as e:
            print(f"Error fetching planes: {e}")
            return []
    
    def get_route_info(self, icao24):
        try:
            token = self.auth_manager.get_access_token()
            if not token:
                print("Failed to get access token, skipping route lookup")
                return None
            
            now = int(time.time())
            # Look back 24 hours to find the latest flight segment
            # This covers both recent takeoffs and long-haul arrivals
            begin_time = now - 86400 
            
            url = f"{self.opensky_config['base_url']}/flights/aircraft"
            response = requests.get(
                url,
                params={"icao24": icao24, "begin": begin_time, "end": now},
                headers={"Authorization": f"Bearer {token}"},
                timeout=10
            )
            
            if response.status_code == 200:
                flights = response.json()
                if flights:
                    # Get the most recent flight
                    latest = max(flights, key=lambda x: x.get("lastSeen", 0))
                    
                    # Try multiple fields for departure
                    dep = (latest.get("estDepartureAirport") or 
                           latest.get("departure"))
                    
                    # Try multiple fields for arrival
                    arr = (latest.get("estArrivalAirport") or 
                           latest.get("arrival"))
                    
                    if dep and arr:
                        return f"{dep} → {arr}"
                    elif dep:
                        return f"From {dep}"
                    elif arr:
                        return f"To {arr}"
                    else:
                        return "Route data unavailable"
            elif response.status_code == 401:
                print("Token expired or invalid")
                self.auth_manager.invalidate_token()
            
            return None
            
        except Exception as e:
            print(f"Route fetch error for {icao24}: {e}")
            return None