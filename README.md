# MCP Weather Server 🌤️

A Model Context Protocol (MCP) server that provides weather tools for AI agents. Fetch real-time weather alerts and forecasts for any US location using the National Weather Service (NWS) API.

## 📋 Features

- **Weather Alerts**: Get active weather alerts for any US state
- **Weather Forecasts**: Retrieve detailed weather forecasts for specific coordinates (latitude/longitude)
- **MCP Integration**: Works with MCP clients over SSE (Server-Sent Events) and stdio transports
- **Async Support**: Built with async/await for high-performance operations
- **LangChain Integration**: Compatible with LangChain for AI agent workflows

## 🛠️ Tech Stack

- **Framework**: FastMCP (Model Context Protocol)
- **Language**: Python 3.13+
- **HTTP Client**: httpx (async)
- **Weather Data**: US National Weather Service (NWS) API
- **AI Integration**: LangChain Groq

## 📦 Installation

### Prerequisites
- Python 3.13 or higher
- pip or uv package manager

### Setup

1. **Clone and navigate to the project:**
   ```bash
   git clone <repository-url>
   cd mcpscratch
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **macOS/Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### Run the Weather Server

```bash
python mcp-server/server.py
```

This starts the MCP server on the specified transport (SSE or stdio).

### Run a Test Client

#### SSE Client (Server-Sent Events):
```bash
python mcp-server/client-sse.py
```

#### Stdio Client:
```bash
python mcp-server/client-stdio.py
```

## 📚 Available Tools

### `get_alerts(state: str) -> str`
Fetch active weather alerts for a US state.

**Parameters:**
- `state`: Two-letter US state code (e.g., `CA`, `NY`, `TX`)

**Example:**
```python
alerts = await get_alerts("CA")
```

### `get_forecast(latitude: float, longitude: float) -> str`
Retrieve weather forecast for a specific location.

**Parameters:**
- `latitude`: Latitude of the location
- `longitude`: Longitude of the location

**Example:**
```python
forecast = await get_forecast(40.7128, -74.0060)  # New York City
```

## 🏗️ Project Structure

```
mcpscratch/
├── main.py                      # Entry point
├── pyproject.toml              # Project metadata and dependencies
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── .gitignore                  # Git ignore rules
├── mcp-server/                 # MCP server implementation
│   ├── server.py              # Main MCP server
│   ├── client-sse.py          # SSE transport client
│   ├── client-stdio.py        # Stdio transport client
│   ├── dockerfile             # Docker configuration
│   └── requirements.txt        # Server dependencies
└── server/                     # Weather utilities (legacy)
    ├── weather.py             # Weather tool definitions
    ├── client.py              # Client utilities
    └── weather.json           # Sample weather data
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory for sensitive configuration:

```env
# Example .env file
GROQ_API_KEY=your_groq_api_key_here
NWS_API_TIMEOUT=30
```

**Note:** The `.env` file is ignored by Git and should not be committed to version control.

## 📡 API Reference

### National Weather Service (NWS) API

The server uses the free, public NWS API:

- **Alerts Endpoint**: `https://api.weather.gov/alerts/active/area/{state}`
- **Points Endpoint**: `https://api.weather.gov/points/{lat},{lon}`
- **Forecast Endpoint**: Retrieved dynamically from points response

No API key required for NWS.

## 🐳 Docker

Build and run the server in Docker:

```bash
docker build -f mcp-server/dockerfile -t mcp-weather .
docker run -p 8000:8000 mcp-weather
```

## 🧪 Testing

Run the included test clients to verify the server:

```bash
# Terminal 1: Start the server
python mcp-server/server.py

# Terminal 2: Run a client
python mcp-server/client-sse.py
```

## 📝 Dependencies

Key dependencies (see `pyproject.toml`):

- `mcp[cli]>=1.27.0` - Model Context Protocol framework
- `mcp-use>=1.7.0` - MCP utilities
- `langchain-groq>=1.1.2` - LangChain Groq integration
- `nest-asyncio>=1.6.0` - Async event loop support
- `httpx` - Async HTTP client

## 🐛 Troubleshooting

### Connection refused
- Ensure the server is running on the correct port (default: 8000)
- Check firewall settings

### API timeouts
- NWS API may be temporarily unavailable
- Increase `timeout` parameter in `make_nws_request()`

### No alerts found
- Some states may not have active alerts
- Verify state code is correct (use standard 2-letter US state codes)

## 📖 Learn More

- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
- [US National Weather Service API](https://www.weather.gov/documentation/services-web-api)
- [LangChain Documentation](https://python.langchain.com/)


