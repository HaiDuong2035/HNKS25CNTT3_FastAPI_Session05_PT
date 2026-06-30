from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UpdateProduct(BaseModel):
    code: str
    name: str
    price: int
    stock: int

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

@app.put('/products/{product_id}')
def update_product(product_id: int, product: UpdateProduct):
    for i, pro in enumerate(products):
        if pro['id'] == product_id:
            for pro in products:
                if pro['id'] != product_id and pro['code'] == product.code:
                    return {
                        "detail": "Product code already exists"
                    }
            if not product.name:
                return {
                    'detail': "Product name can not be left blank"
                }
            if product.price <= 0:
                return {
                    'detail': 'Product price must be higher than 0'
                }
            if product.stock < 0:
                return {
                    'detail': 'Product stock can not be negative'
                }
            products[i] = {
                'id': product_id,
                'code': product.code,
                'name': product.name,
                'price': product.price,
                'stock': product.stock
            }
            return {
                'message': 'Update successful',
                'data': products[i]
            }
    return {
        "detail": "Product not found"
    }