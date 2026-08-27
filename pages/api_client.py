import requests
from typing import Final, Optional, List, Dict, Any
from pages.api_models import TestDataConfig

class ToolshopApiClient:
    def __init__(self, config: TestDataConfig):
        self._HEADER_ACCEPT_KEY: Final[str] = "Accept"
        self._HEADER_ACCEPT_VALUE: Final[str] = "application/json"
        
        self._RESPONSE_DATA_KEY: Final[str] = "data"
        self._PRODUCT_NAME_KEY: Final[str] = "name"
        self._PRODUCT_ID_KEY: Final[str] = "id"

        self.base_url: Final[str] = config.base_api_url
        self.endpoint: Final[str] = config.products_endpoint
        
        self.session = requests.Session()
        self.session.headers.update({self._HEADER_ACCEPT_KEY: self._HEADER_ACCEPT_VALUE})

    def get_all_products(self) -> List[Dict[str, Any]]:
        """Получить полный список товаров со склада API."""
        response = self.session.get(f"{self.base_url}{self.endpoint}")
        assert response.status_code == 200, f"Ошибка API склада: {response.status_code}"
        return response.json()[self._RESPONSE_DATA_KEY]

    def find_product_id_by_name(self, product_name: str) -> Optional[str]:
        """Найти ID товара на складе по его имени."""
        products = self.get_all_products()
        for product in products:
            if product[self._PRODUCT_NAME_KEY] == product_name:
                return product[self._PRODUCT_ID_KEY]
        return None

    def close(self) -> None:
        self.session.close()