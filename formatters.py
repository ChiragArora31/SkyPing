"""
Code conversion mappings for Indian and international airlines/airports
"""

# ICAO to IATA airline code mapping
AIRLINE_CODES = {
    # Indian Airlines
    "IGO": "6E",      # IndiGo
    "AIC": "AI",      # Air India
    "VTI": "UK",      # Vistara
    "AXB": "9I",      # Alliance Air
    "SEJ": "SG",      # SpiceJet
    "GOW": "G8",      # Go First
    "AIE": "IX",      # Air India Express
    "JAI": "S5",      # Air Asia India
    "AAR": "QP",      # Akasa Air
    
    # International Airlines (common in India)
    "UAE": "EK",      # Emirates
    "ETD": "EY",      # Etihad
    "QTR": "QR",      # Qatar Airways
    "SVA": "SV",      # Saudi Arabian Airlines
    "THY": "TK",      # Turkish Airlines
    "SIA": "SQ",      # Singapore Airlines
    "THA": "TG",      # Thai Airways
    "MAS": "MH",      # Malaysia Airlines
    "BAW": "BA",      # British Airways
    "KLM": "KL",      # KLM
    "AFL": "SU",      # Aeroflot
}

# ICAO to IATA airport code mapping (Indian airports + popular international)
AIRPORT_CODES = {
    # Major Indian Airports
    "VAPO": "PNQ",    # Pune
    "VABB": "BOM",    # Mumbai
    "VIDP": "DEL",    # Delhi
    "VOBL": "BLR",
    "VOMM": "MAA",    # Chennai
    "VECC": "CCU",    # Kolkata
    "VOMM": "HYD",    # Hyderabad (also VOHS)
    "VOHS": "HYD",    # Hyderabad
    "VAGO": "GOI",    # Goa
    "VOCB": "COK",    # Kochi
    "VOTV": "TRV",    # Thiruvananthapuram
    "VABJ": "JAI",    # Jaipur
    "VAAH": "AMD",    # Ahmedabad
    "VILK": "IXL",    # Leh
    "VISR": "SXR",    # Srinagar
    "VOCI": "IXC",    # Chandigarh
    "VASC": "IXU",    # Coimbatore
    
    # International (common destinations from India)
    "OMDB": "DXB",    # Dubai
    "OMAA": "AUH",    # Abu Dhabi
    "OTHH": "DOH",    # Doha
    "WSSS": "SIN",    # Singapore
    "VTBS": "BKK",    # Bangkok
    "WMKK": "KUL",    # Kuala Lumpur
    "EGLL": "LHR",    # London Heathrow
    "LFPG": "CDG",    # Paris CDG
    "EDDF": "FRA",    # Frankfurt
    "UUEE": "SVO",    # Moscow
}

def convert_airline_code(icao_airline):
    """Convert ICAO airline code to IATA (e.g., IGO -> 6E)"""
    return AIRLINE_CODES.get(icao_airline, icao_airline)

def convert_airport_code(icao_airport):
    """Convert ICAO airport code to IATA (e.g., VAPO -> PNQ)"""
    if not icao_airport:
        return "Unknown"
    return AIRPORT_CODES.get(icao_airport, icao_airport)

def format_callsign_to_flight_number(callsign):
    """
    Convert callsign to more readable format
    Examples:
      IGO389F -> 6E389F
      AIC2506 -> AI2506
    """
    if not callsign or callsign == "Unknown":
        return callsign
    
    # Try to extract airline code (usually first 3 chars)
    if len(callsign) >= 3:
        icao_code = callsign[:3]
        flight_num = callsign[3:]
        
        iata_code = convert_airline_code(icao_code)
        return f"{iata_code}{flight_num}"
    
    return callsign
