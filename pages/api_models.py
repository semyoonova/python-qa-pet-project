from pydantic import BaseModel

class AppConfig(BaseModel):
    base_ui_url: str
    base_api_url: str
    products_endpoint: str
    target_product_name: str