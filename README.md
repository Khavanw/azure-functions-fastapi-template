# Azure Functions with FastAPI Template

A production-ready template for building serverless APIs using Azure Functions with FastAPI integration. This template provides a clean, modular architecture that combines the power of FastAPI with the scalability of Azure Functions.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Clone the Repository](#clone-the-repository)
  - [Environment Setup](#environment-setup)
  - [Configuration](#configuration)
  - [Running Locally](#running-locally)
- [API Documentation](#api-documentation)
- [Deployment](#deployment)
- [Development Guidelines](#development-guidelines)
- [Contributing](#contributing)
- [License](#license)

## Overview

This template integrates FastAPI into Azure Functions using the ASGI middleware, allowing you to leverage FastAPI's features (automatic OpenAPI documentation, request validation, dependency injection) while deploying to Azure Functions' serverless infrastructure.

## Features

- FastAPI integration with Azure Functions (ASGI)
- Modular project structure with versioned API endpoints
- Pydantic-based settings management with environment variable support
- CORS middleware pre-configured
- Built-in health check endpoints
- VS Code debugging configuration included
- Ready for Azure OpenAI and Azure Storage integration

## Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.9 or higher
- Azure Functions Core Tools v4.x
- Visual Studio Code (recommended)
- Azure Functions extension for VS Code
- Python extension for VS Code
- An Azure account (for deployment)

## Project Structure

```
project-root/
|-- function_app.py          # Azure Functions entry point
|-- host.json                 # Azure Functions host configuration
|-- local.settings.json       # Local environment settings (not committed)
|-- requirements.txt          # Python dependencies
|-- .env                      # Environment variables (not committed)
|-- WrapperFunction/          # FastAPI application wrapper
|   |-- __init__.py
|   |-- app.py                # FastAPI app initialization
|-- src/
|   |-- api/
|   |   |-- v1/
|   |       |-- router.py     # API v1 router configuration
|   |       |-- endpoints/    # API endpoint modules
|   |           |-- health.py # Health check endpoint
|   |-- core/
|   |   |-- settings.py       # Application settings (Pydantic)
|   |-- pipeline/             # Data processing pipelines
|   |-- providers/            # External service providers
|   |-- schemas/              # Pydantic models/schemas
|   |-- utils/                # Utility functions
|-- .vscode/                  # VS Code configuration
    |-- extensions.json       # Recommended extensions
    |-- launch.json           # Debug configuration
    |-- settings.json         # Workspace settings
    |-- tasks.json            # Build and run tasks
```

## Getting Started

### Clone the Repository

```bash
git clone <repository-url>
cd <project-directory>
```

### Environment Setup

1. Create a virtual environment:

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

### Configuration

1. Create a `.env` file in the project root with the following variables:

```env
# Application Settings
APP_NAME=Your Application Name
APP_VERSION=1.0.0
LOG_LEVEL=INFO

# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT=your-deployment-name

# Azure Storage Configuration
AZURE_STORAGE_CONNECTION_STRING=your-storage-connection-string

# Performance Settings
MAX_CONCURRENT_REQUESTS=10
```

2. Update `local.settings.json` for Azure Functions local development:

```json
{
  "IsEncrypted": false,
  "Values": {
    "AzureWebJobsStorage": "UseDevelopmentStorage=true",
    "FUNCTIONS_WORKER_RUNTIME": "python"
  }
}
```

### Running Locally

#### Option 1: Using VS Code (Recommended)

1. Open the project in VS Code
2. Press `F5` to start debugging
3. The function will start with the debugger attached

#### Option 2: Using Azure Functions Core Tools

```bash
func start
```

#### Option 3: Using Uvicorn (FastAPI only, without Azure Functions)

```bash
python -m WrapperFunction.app
```

The API will be available at:
- Root: `http://localhost:7071/`
- API v1: `http://localhost:7071/api/v1/`
- Health Check: `http://localhost:7071/api/v1/health`

## API Documentation

Once the application is running, access the interactive API documentation:

- Swagger UI: `http://localhost:7071/api/docs`
- ReDoc: `http://localhost:7071/api/redoc`
- OpenAPI JSON: `http://localhost:7071/api/openapi.json`

## Deployment

### Deploy to Azure

1. Login to Azure:

```bash
az login
```

2. Create a Function App in Azure (if not exists):

```bash
az functionapp create \
  --resource-group <resource-group> \
  --consumption-plan-location <location> \
  --runtime python \
  --runtime-version 3.11 \
  --functions-version 4 \
  --name <function-app-name> \
  --storage-account <storage-account-name>
```

3. Configure application settings in Azure:

```bash
az functionapp config appsettings set \
  --name <function-app-name> \
  --resource-group <resource-group> \
  --settings \
    APP_NAME="Your Application Name" \
    AZURE_OPENAI_ENDPOINT="your-endpoint" \
    AZURE_OPENAI_API_KEY="your-key" \
    # Add other required settings
```

4. Deploy the application:

```bash
func azure functionapp publish <function-app-name>
```

Or use VS Code:
- Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on macOS)
- Select "Azure Functions: Deploy to Function App"
- Follow the prompts

## Development Guidelines

### Adding New Endpoints

1. Create a new file in `src/api/v1/endpoints/`:

```python
# src/api/v1/endpoints/your_endpoint.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/your-path")
async def your_function():
    return {"message": "Hello, World!"}
```

2. Register the router in `src/api/v1/router.py`:

```python
from .endpoints import health, your_endpoint

api_router = APIRouter(prefix="/v1")
api_router.include_router(health.router, tags=["health"])
api_router.include_router(your_endpoint.router, tags=["your-tag"])
```

### Adding Pydantic Schemas

Create schema files in `src/schemas/`:

```python
# src/schemas/your_schema.py
from pydantic import BaseModel

class YourRequest(BaseModel):
    field_name: str
    optional_field: int = 0

class YourResponse(BaseModel):
    result: str
    status: str
```

### Environment Variables

Add new environment variables to:

1. `src/core/settings.py` - Define the variable in the Settings class
2. `.env` - Add the actual value (local development)
3. Azure Function App settings (production)

## Contributing

We welcome contributions to this project. Please follow these guidelines:

### How to Contribute

1. Fork the repository
2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Make your changes following the project structure
4. Write or update tests if applicable
5. Commit your changes with clear, descriptive messages:
   ```bash
   git commit -m "Add: description of the feature"
   ```
6. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
7. Open a Pull Request with a detailed description

### Coding Standards

- Follow PEP 8 style guidelines
- Use type hints for function parameters and return values
- Write docstrings for public functions and classes
- Keep functions focused and modular
- Use meaningful variable and function names

### Commit Message Format

- `Add:` for new features
- `Fix:` for bug fixes
- `Update:` for updates to existing features
- `Remove:` for removed features
- `Docs:` for documentation changes
- `Refactor:` for code refactoring

### Pull Request Guidelines

- Ensure your code passes all existing tests
- Update documentation if needed
- Keep pull requests focused on a single feature or fix
- Provide a clear description of changes

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Author

**Kha Nguyen**  
Email: vankha.contact@gmail.com

---

For questions or support, please open an issue in the repository or contact the author directly.
