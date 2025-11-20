# SkyPing ✈️

Real-time flight tracking system that sends macOS notifications when aircraft take off or land at your specified location.

## Features

- 🛫 **Real-time Flight Tracking** - Monitor aircraft movements in defined geographical areas
- 🔔 **macOS Notifications** - Get instant alerts with flight details when planes are detected
- 🌍 **Route Information** - Display origin and destination for each flight
- 📊 **Vertical Speed Monitoring** - Track ascending/descending aircraft activity
- ⚙️ **Configurable Locations** - Easy setup for any airport or geographical area
- 🔐 **OpenSky Network Integration** - Leverages OpenSky's comprehensive flight data

## Prerequisites

- Python 3.7+
- macOS (for notifications)
- OpenSky Network API credentials

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/SkyPing.git
   cd SkyPing
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure OpenSky API credentials**
   
   Copy the example settings file and add your credentials:
   ```bash
   cp config/settings.example.json config/settings.json
   ```
   
   Then edit `config/settings.json` with your OpenSky Network credentials:
   ```json
   {
     "opensky": {
       "client_id": "your-client-id",
       "client_secret": "your-client-secret"
     }
   }
   ```

   To obtain credentials:
   - Register at [OpenSky Network](https://opensky-network.org/)
   - Create an OAuth application in your account settings
   - Copy the client ID and secret to the config file

4. **Configure tracking location** (optional)
   
   Edit `config/locations.json` to add or modify tracking areas:
   ```json
   {
     "location_key": {
       "name": "Airport Name",
       "lamin": 18.20,
       "lamax": 19.00,
       "lomin": 73.50,
       "lomax": 74.50
     }
   }
   ```

## Usage

### Start tracking flights

```bash
python main.py pnq_airport
```

Replace `pnq_airport` with your configured location key.

### List available locations

```bash
python main.py --list-locations
```

### Stop tracking

Press `Ctrl+C` to gracefully stop the tracking system.

## How It Works

1. **Area Monitoring** - Polls the OpenSky Network API every 10 seconds for aircraft in the defined bounding box
2. **Altitude Filtering** - Focuses on low-altitude aircraft (< 4000m) to detect takeoffs and landings
3. **Route Lookup** - Fetches origin and destination information for each detected aircraft
4. **Smart Notifications** - Sends macOS notifications with:
   - Flight number (converted from callsign)
   - Flight status (Ascending/Descending/Level)
   - Route (Origin → Destination)
   - Vertical speed
   - Link to live tracking on ADS-B Exchange

5. **Duplicate Prevention** - Tracks seen aircraft to avoid duplicate notifications

## Configuration

### Settings (`config/settings.json`)

| Setting | Description | Default |
|---------|-------------|---------|
| `tracking.poll_interval` | Seconds between API polls | 10 |
| `notifications.enabled` | Enable/disable notifications | true |
| `notifications.sound` | Play sound with notifications | true |

### Locations (`config/locations.json`)

Define bounding boxes using latitude/longitude coordinates:
- `lamin`: Minimum latitude
- `lamax`: Maximum latitude
- `lomin`: Minimum longitude
- `lomax`: Maximum longitude

## Project Structure

```
SkyPing/
├── main.py              # Main entry point
├── tracker.py           # Flight tracking logic
├── opensky.py           # OpenSky API client
├── notifications.py     # macOS notification handler
├── auth.py              # OAuth authentication
├── config.py            # Configuration management
├── formatters.py        # Airport/callsign formatters
└── config/
    ├── settings.json    # Application settings
    └── locations.json   # Tracking locations
```

## API Rate Limits

OpenSky Network has rate limits:
- **Anonymous**: 100 requests/day
- **Authenticated**: 400 requests/day (with OpenSky account)
- **With credentials**: 4000 requests/day (recommended)

With a 10-second poll interval, authenticated access is recommended.

## Limitations

- OpenSky Network coverage varies by region (better in Europe/North America)
- Aircraft must have active ADS-B transponders
- Route information may not always be available
- macOS-specific notifications (Linux/Windows would need alternative notification systems)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Acknowledgments

- [OpenSky Network](https://opensky-network.org/) for providing free flight tracking data
- [ADS-B Exchange](https://globe.adsbexchange.com/) for live flight tracking visualization

## Support

If you encounter issues:
1. Verify your OpenSky credentials are correct
2. Check that your location bounding box is properly configured
3. Ensure you have an active internet connection
4. Confirm Python dependencies are installed

For additional help, please open an issue on GitHub.
