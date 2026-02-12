import json
import logging
import time
from typing import Dict, Any
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp


class ApiLoggerMiddleware(BaseHTTPMiddleware):
    """
    Middleware pour logger les requêtes et réponses FastAPI dans la console.
    Capture toutes les informations importantes:
    - méthode, URL, headers, body, temps de réponse, etc.
    """

    def __init__(
        self,
        app: ASGIApp,
        logger_name: str = "api_logger",
        log_level: int = logging.INFO,
    ):
        super().__init__(app)
        self.logger = logging.getLogger(logger_name)
        self.logger.setLevel(log_level)

        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.time()

        request_data = await self._get_request_data(request)

        self.logger.info(
            f" REQUEST: {request_data['method']} {request_data['url']}"
        )
        self.logger.info(
            f" Headers: {json.dumps(dict(request_data['headers']), indent=2)}"
        )

        if request_data.get("body"):
            self.logger.info(
                f"   Body: {json.dumps(request_data['body'], indent=2)}"
            )

        response = await call_next(request)

        process_time = time.time() - start_time

        response_data = await self._get_response_data(response)

        self.logger.info(
            f" RESPONSE: {response_data['status_code']} ({process_time:.3f}s)"
        )
        self.logger.info(
            f" Headers: {json.dumps(dict(response_data['headers']), indent=2)}"
        )

        if response_data.get("body"):
            self.logger.info(
                f"   Body: {json.dumps(response_data['body'], indent=2)}"
            )

        response.headers["X-Process-Time"] = str(process_time)

        return response

    async def _get_request_data(self, request: Request) -> Dict[str, Any]:
        """Extraire les données de la requête"""
        data = {
            "method": request.method,
            "url": str(request.url),
            "headers": request.headers,
            "query_params": dict(request.query_params),
            "client": (
                f"{request.client.host}:{request.client.port}"
                if request.client
                else None
            ),
            "body": None,
        }

        if request.method in ["POST", "PUT", "PATCH"]:
            try:
                body = await request.body()
                if body:
                    body_str = body.decode("utf-8", errors="replace")
                    try:
                        data["body"] = json.loads(body_str)
                    except (json.JSONDecodeError, UnicodeDecodeError):
                        try:
                            from urllib.parse import parse_qs
                            parsed_form = parse_qs(body_str)
                            form_data = {}
                            for key, values in parsed_form.items():
                                form_data[key] = (
                                    values[0] if len(values) == 1 else values
                                )
                            data["body"] = form_data
                        except Exception:
                            data["body"] = body_str
            except Exception as e:
                self.logger.warning(
                    f"Impossible de lire le body de la requête: {e}"
                )

        return data

    async def _get_response_data(self, response: Response) -> Dict[str, Any]:
        """Extraire les données de la réponse"""
        data = {
            "status_code": response.status_code,
            "headers": response.headers,
            "body": None,
        }

        try:
            if hasattr(response, "body"):
                body = response.body
                if body:
                    try:
                        data["body"] = json.loads(body.decode())
                    except (json.JSONDecodeError, UnicodeDecodeError):
                        data["body"] = body.decode("utf-8", errors="replace")
        except Exception as e:
            self.logger.warning(
                f"Impossible de lire le body de la réponse: {e}"
            )

        return data


def add_api_logger(
    app,
    logger_name: str = "api_logger",
    log_level: int = logging.INFO,
):
    """
    Ajoute le ApiLoggerMiddleware à une application FastAPI

    Usage:
        from fastapi import FastAPI
        from fastapi_api_logger import add_api_logger

        app = FastAPI()
        add_api_logger(app)
    """
    app.add_middleware(
        ApiLoggerMiddleware, logger_name=logger_name, log_level=log_level
    )
