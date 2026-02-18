from typing import Any, List

import requests
from requests.exceptions import RequestException


class Samson:
    url: str = "https://api.samsonopt.ru/v1/sku"
    api_key: str = ""

    def __init__(self, api_key: str) -> None:
        self.api_key = api_key

    def get_goods(
        self,
        pagination_count: int = 10000,
        pagination_page: int = 1,
        category: List[str] = [],
    ) -> Any:
        headers = {
            "Accept": "application/json",
            "User-Agent": "string",
            "Accept-Encoding": "gzip",
        }
        try:
            r = requests.get(
                url=self.url,
                params={
                    "api_key": self.api_key,
                    "pagination_count": pagination_count,
                    "pagination_page": pagination_page,
                    "category": category,
                },
                headers=headers,
            )
            return r.json()
        except RequestException as e:
            print(f"{e}")
