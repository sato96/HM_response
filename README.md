# HM_response

A Python package for handling standardized responses in the HomeManager (HM) ecosystem, with support for Flask integration and media content handling.

## Installation

You can install the package using poetry:

```bash
poetry add HM_response
```

## Features

- Standardized response format for HomeManager ecosystem
- Support for Flask HTTP responses
- Media file handling (images, video, audio) with base64 conversion
- JSON serialization and deserialization
- Flexible response customization

## Usage

### Basic Response

```python
from HM_response import MsgResponse

# Create a simple response
response = MsgResponse(
    status="ok",
    data={"key": "value"},
    response="Operation successful"
)

# Convert to JSON
json_output = response.json()
```

### Flask Integration

```python
from flask import Flask
from HM_response import MsgResponse

app = Flask(__name__)

@app.route("/api/example")
def example():
    response = MsgResponse(
        status="ok",
        data={"result": "success"},
        status_code=200
    )
    return response.flask_response()
```

### Media Handling

```python
# Response with image
response = MsgResponse(
    status="ok",
    data={"type": "image"},
    img_path="/path/to/image.jpg"
)

# Response with pre-encoded base64 content
response = MsgResponse(
    status="ok",
    data={"type": "image"},
    img_base64="base64_encoded_string"
)
```

## API Reference

### MsgResponse Class

Main class for creating responses with the following parameters:

- `status`: Status string (e.g. "ok", "ko")
- `data`: Response data content
- `response`: Response message (optional)
- `img_path`: Path to image file (optional)
- `video_path`: Path to video file (optional)
- `audio_path`: Path to audio file (optional)
- `img_base64`: Image in base64 format (optional)
- `video_base64`: Video in base64 format (optional)
- `audio_base64`: Audio in base64 format (optional)
- `status_code`: HTTP status code (optional)

## Dependencies

- Python ≥ 3.10
- Flask
- Requests
- aiocoap
- paho-mqtt

## License

MIT License