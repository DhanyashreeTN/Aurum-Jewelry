"""URL -> handler table."""
from .handlers.catalog import categories, products, product
from .handlers.account import register, login, logout, me, wl_list, wl_add, wl_del
from .handlers.orders import place_order, my_orders
from .handlers.admin import (a_prod_add, a_prod_edit, a_prod_del, a_upload, a_cat_add, a_cat_edit,
                             a_orders, a_order_status, a_customers, a_report)

ROUTES = [('GET', r'/api/categories', categories), ('GET', r'/api/products', products), ('GET', r'/api/products/(\d+)', product),
 ('POST', r'/api/register', register), ('POST', r'/api/login', login), ('POST', r'/api/logout', logout), ('GET', r'/api/me', me),
 ('GET', r'/api/wishlist', wl_list), ('POST', r'/api/wishlist/(\d+)', wl_add), ('DELETE', r'/api/wishlist/(\d+)', wl_del),
 ('POST', r'/api/orders', place_order), ('GET', r'/api/orders', my_orders),
 ('POST', r'/api/admin/products', a_prod_add), ('PUT', r'/api/admin/products/(\d+)', a_prod_edit), ('DELETE', r'/api/admin/products/(\d+)', a_prod_del),
 ('POST', r'/api/admin/upload', a_upload), ('POST', r'/api/admin/categories', a_cat_add), ('PUT', r'/api/admin/categories/(\d+)', a_cat_edit),
 ('GET', r'/api/admin/orders', a_orders), ('PUT', r'/api/admin/orders/(\d+)', a_order_status), ('GET', r'/api/admin/customers', a_customers), ('GET', r'/api/admin/report', a_report)]
