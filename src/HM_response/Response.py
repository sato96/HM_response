import json
import base64
from pathlib import Path


class MsgResponse:
    def __init__(self, status, data, response="", img_path=None, video_path=None, audio_path=None, 
                 img_base64=None, video_base64=None, audio_base64=None, status_code=None, extra=None):
        '''Class that represents HM response content
        
        Args:
            status: Status string (e.g. "ok", "ko")
            data: Response data content
            response: Response message
            img_path: Path to image file (will be converted to base64)
            video_path: Path to video file (will be converted to base64)
            audio_path: Path to audio file (will be converted to base64)
            img_base64: Image already in base64 format (skip file reading)
            video_base64: Video already in base64 format (skip file reading)
            audio_base64: Audio already in base64 format (skip file reading)
            status_code: HTTP status code
            extra: dict opzionale di chiavi aggiuntive di primo livello (es. {"results": [...]}),
                   aggiunte all'output di dict()/json() senza toccare status/data/response
        '''
        self.__status_code = status_code
        self.__data = data
        self.__response = response
        self.__status = status
        self.__img_path = img_path
        self.__video_path = video_path
        self.__audio_path = audio_path
        self.__img_base64 = img_base64
        self.__video_base64 = video_base64
        self.__audio_base64 = audio_base64
        self.__extra = dict(extra) if extra else {}

    @property
    def extra(self):
        return self.__extra

    @extra.setter
    def extra(self, value):
        self.__extra = dict(value) if value else {}

    # Getter and Setter for status_code
    @property
    def status_code(self):
        return self.__status_code

    @status_code.setter
    def status_code(self, value):
        self.__status_code = value

    # Getter and Setter for data
    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, value):
        self.__data = value

    # Getter and Setter for response
    @property
    def response(self):
        return self.__response

    @response.setter
    def response(self, value):
        self.__response = value

    # Getter and Setter for status
    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value

    # Getter and Setter for img_path
    @property
    def img_path(self):
        return self.__img_path

    @img_path.setter
    def img_path(self, value):
        self.__img_path = value

    # Getter and Setter for video_path
    @property
    def video_path(self):
        return self.__video_path

    @video_path.setter
    def video_path(self, value):
        self.__video_path = value

    # Getter and Setter for audio_path
    @property
    def audio_path(self):
        return self.__audio_path

    @audio_path.setter
    def audio_path(self, value):
        self.__audio_path = value

    # Getter and Setter for img_base64
    @property
    def img_base64(self):
        return self.__img_base64

    @img_base64.setter
    def img_base64(self, value):
        self.__img_base64 = value

    # Getter and Setter for video_base64
    @property
    def video_base64(self):
        return self.__video_base64

    @video_base64.setter
    def video_base64(self, value):
        self.__video_base64 = value

    # Getter and Setter for audio_base64
    @property
    def audio_base64(self):
        return self.__audio_base64

    @audio_base64.setter
    def audio_base64(self, value):
        self.__audio_base64 = value

    def _get_media_base64(self, media_type):
        '''Gets the base64 of a media, prioritizing already present base64
        
        Args:
            media_type: Media type ('img', 'video', 'audio')
        '''
        base64_attr = f"_MsgResponse__{media_type}_base64"
        path_attr = f"_MsgResponse__{media_type}_path"
        
        # If we already have base64, use it
        base64_value = getattr(self, base64_attr)
        if base64_value:
            return base64_value
        
        # Otherwise convert from path
        path_value = getattr(self, path_attr)
        if path_value:
            return self._file_to_base64(path_value)
        
        return None

    def _file_to_base64(self, file_path):
        '''Converts a file to base64 string'''
        if file_path is None:
            return None
        try:
            path = Path(file_path)
            if not path.exists():
                return None
            with open(path, 'rb') as f:
                return base64.b64encode(f.read()).decode('utf-8')
        except Exception as e:
            print(f"Errore nella conversione base64 di {file_path}: {e}")
            return None

    def json(self, include_media_base64=True):
        '''Convert the response to a json object'''
        return json.dumps(self.dict(include_media_base64=include_media_base64))

    def dict(self, include_media_base64=True):
        '''Convert the response to a dict object'''
        response_data = {
            "status": self.__status,
            "data": self.__data,
            "response": self.__response
        }

        # Add media in base64 if requested
        if include_media_base64:
            img_b64 = self._get_media_base64('img')
            if img_b64:
                response_data["img_base64"] = img_b64
            
            video_b64 = self._get_media_base64('video')
            if video_b64:
                response_data["video_base64"] = video_b64
            
            audio_b64 = self._get_media_base64('audio')
            if audio_b64:
                response_data["audio_base64"] = audio_b64
        else:
            # Otherwise include only paths
            response_data["img_path"] = self.__img_path
            response_data["video_path"] = self.__video_path
            response_data["audio_path"] = self.__audio_path
        for k, v in self.__extra.items():
            response_data.setdefault(k, v)      # mai sovrascrivere le chiavi standard
        return response_data

    def flask_response(self, status_code=None, include_media_base64=True):
        '''Convert the response to a flask response
        
        Args:
            status_code: HTTP status code (optional, uses object's status_code if not specified)
            include_media_base64: If True, includes media in base64 format in JSON response
        '''
        if status_code is not None:
            self.__status_code = status_code
        

        from flask import make_response   # import lazy: il modulo si importa anche senza Flask
        flask_resp = make_response(self.json(include_media_base64=include_media_base64), self.__status_code or 200)
        flask_resp.headers['Content-Type'] = 'application/json'
        return flask_resp

    def fastapi_response(self, status_code=None, include_media_base64=True):
        '''Come flask_response() ma per FastAPI/Starlette (import lazy)'''
        from fastapi.responses import JSONResponse
        if status_code is not None:
            self.__status_code = status_code
        return JSONResponse(self.dict(include_media_base64=include_media_base64),
                            status_code=self.__status_code or 200)

    @staticmethod
    def from_json(json_data):
        '''Create a MsgResponse object from a json object'''
        data = json.loads(json_data)
        known = {"status", "data", "response", "img_path", "video_path", "audio_path", "img_base64",
                 "video_base64", "audio_base64", "status_code"}
        return MsgResponse(
            status=data.get("status"),
            data=data.get("data"),
            response=data.get("response", ""),
            img_path=data.get("img_path"),
            video_path=data.get("video_path"),
            audio_path=data.get("audio_path"),
            img_base64=data.get("img_base64"),
            video_base64=data.get("video_base64"),
            audio_base64=data.get("audio_base64"),
            status_code=data.get("status_code"),
            extra={k: v for k, v in data.items() if k not in known}
        )