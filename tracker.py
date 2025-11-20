import time
from opensky import FlightService
from notifications import NotificationManager
from config import Config

class FlightTracker:
    def __init__(self, location_key):
        self.config = Config()
        self.location_config = self.config.get_location(location_key)
        
        if not self.location_config:
            raise ValueError(f"Location '{location_key}' not found in configuration")
        
        self.flight_service = FlightService()
        self.notification_manager = NotificationManager()
        self.tracking_config = self.config.get_tracking_config()
        self.seen_planes = set()
        
        self.location_params = {
            "lamin": self.location_config["lamin"],
            "lamax": self.location_config["lamax"],
            "lomin": self.location_config["lomin"],
            "lomax": self.location_config["lomax"]
        }
    
    def start_tracking(self):
        print(f"Starting flight tracking for: {self.location_config['name']}")
        print("Press Ctrl+C to stop")
        
        while True:
            try:
                states = self.flight_service.get_planes_in_area(self.location_params)
                
                # Log summary of what we found
                if states:
                    print(f"\n[SCAN] Found {len(states)} plane(s) in area")
                else:
                    print(f"\n[SCAN] No planes detected in area")
                
                for plane in states:
                    icao24 = plane[0]
                    callsign = plane[1].strip() if plane[1] else "Unknown"
                    country = plane[2] or "Unknown"
                    alt = int(plane[7]) if plane[7] else 0
                    vertical_rate = plane[11] if plane[11] is not None else 0
                    
                    # Log every plane we see (for debugging coverage issues)
                    status_emoji = "⬆️" if vertical_rate > 0.5 else "⬇️" if vertical_rate < -0.5 else "➡️"
                    print(f"[DETECTED] {status_emoji} {callsign:10s} | {icao24} | {vertical_rate:6.1f} m/s")
                    
                    # Detect ALL planes (Takeoff & Landing)
                    if icao24 not in self.seen_planes:
                        self.seen_planes.add(icao24)
                        
                        route = self.flight_service.get_route_info(icao24) or "Route info unavailable"
                        
                        # Filter: Low/Medium altitude only (< 4000m)
                        # Increased to catch planes that may be detected slightly higher
                        # Still filters out high-altitude overflights (>10,000m)
                        if alt < 4000:
                            print(f"[NOTIFY] {callsign} | {icao24} | {vertical_rate} m/s | {route}")
                            
                            adsb_url = f"{self.config.get_setting('adsb_exchange.base_url')}/?icao={icao24}"
                            
                            # Determine status
                            if vertical_rate > 0.5:
                                status = "Ascending"
                            elif vertical_rate < -0.5:
                                status = "Descending"
                            else:
                                status = "Level Flight"
                            
                            # Format Route with IATA codes
                            from formatters import convert_airport_code, format_callsign_to_flight_number
                            
                            from_loc = "Unknown"
                            to_loc = "Unknown"
                            
                            if "→" in route:
                                parts = route.split("→")
                                from_loc = convert_airport_code(parts[0].strip())
                                to_loc = convert_airport_code(parts[1].strip())
                            elif "From" in route:
                                icao_code = route.replace("From", "").strip()
                                from_loc = convert_airport_code(icao_code)
                            elif "To" in route:
                                icao_code = route.replace("To", "").strip()
                                to_loc = convert_airport_code(icao_code)
                            
                            # Convert callsign to flight number format
                            flight_number = format_callsign_to_flight_number(callsign)
                            
                            # Format vertical speed with sign
                            vspeed_sign = "+" if vertical_rate >= 0 else ""
                            vspeed_str = f"{vspeed_sign}{vertical_rate:.1f}"
                            
                            # Standard notification format
                            title = f"✈️ {flight_number} — {status}"
                            subtitle = ""
                            message = f"{from_loc} → {to_loc}\nVertical Speed: {vspeed_str} m/s"
                            
                            self.notification_manager.send_notification(title, message, subtitle, url=adsb_url)
                        else:
                            print(f"[SKIP] {callsign} | {alt} m | Too high (> 4000m)")
                        
            except KeyboardInterrupt:
                print("\nStopping flight tracking...")
                break
            except Exception as e:
                print(f"Error in tracking loop: {e}")
            
            time.sleep(self.tracking_config["poll_interval"])