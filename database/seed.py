"""Sample data: admin + test customer, 3 categories, 12 products."""
import json

SEED = {'gold': ('Gold Ornaments', 'Timeless 22K & 18K gold, crafted for celebrations.',
  [('Temple Lakshmi Necklace', 'Antique-finish 22K gold necklace with Lakshmi motif.', 185000, '32 g'), ('Classic Gold Bangles (Set of 2)', 'Handcrafted 22K plain bangles with matte finish.', 142000, '24 g'),
   ('Floral Jhumka Earrings', '22K gold jhumkas with delicate filigree.', 48500, '8 g'), ('Men\'s Gold Chain', '22K rope chain, 20 inch.', 96000, '16 g')]),
 'silver': ('Silver Ornaments', 'Pure 925 sterling silver, from anklets to pooja items.',
  [('Oxidised Silver Anklets', '925 silver payal with ghungroo bells.', 4200, '40 g'), ('Silver Pooja Thali Set', 'Hand-engraved 925 silver thali with accessories.', 18500, '210 g'),
   ('Sterling Silver Pendant', 'Minimal circular pendant with 18 inch chain.', 2600, '6 g'), ('Silver Kids Kada', 'Adjustable silver bracelet for kids.', 3100, '18 g')]),
 'diamond': ('Diamond Jewellery', 'IGI-certified diamonds set in 18K gold.',
  [('Solitaire Engagement Ring', '0.50 ct VS1 round solitaire, 18K white gold.', 125000, '3 g'), ('Diamond Studs', '0.30 ct total, VVS, 18K gold.', 38000, '2 g'),
   ('Eternity Diamond Bracelet', 'Tennis bracelet, 1.2 ct total weight.', 215000, '9 g'), ('Heart Pendant Set', 'Pendant with matching earrings, 0.45 ct.', 67000, '6 g')])}


PHOTO_SETS = {
    'gold': [
        'https://d25g9z9s77rn4i.cloudfront.net/uploads/product/1181/1671099697_00ececa2145ecf1ea94a.png?id=2EZzhpui',
        'https://onyadiamonds.com/cdn/shop/files/NOD3441_12.png?v=1776425394&width=2048',
        'https://www.aniljewellers.shop/images/gold_diamond_necklace_collection.png'
    ],
    'silver': [
        'https://balajijeweller.com/cdn/shop/files/4_d613e6c1-c039-4ca2-9c1a-961fefd2a1c7.png?v=1780141927&width=1100',
        'https://tuanz.in/cdn/shop/files/TMB-159_2_26703707-0614-483c-b426-c915b3a71bd4_1200x1200.png',
        'https://veyaa.in/cdn/shop/files/VYB39-FRONT.jpg?v=1758363339'
    ],
    'diamond': [
        'https://www.ritani.com/cdn-cgi/image/width%3D3840%2Cquality%3D90/https%3A/mp20-assets.ritani.com/cms/JM_Banner_Mobile_4538a15f38/JM_Banner_Mobile_4538a15f38.webp',
        'https://trejours.com/storage/products/LvDg87Ysku0LOUyKXdDWnY2kYOCoTOQ29W6UBegu.png',
        'https://veyaa.in/cdn/shop/files/VYB39-FRONT.jpg?v=1758363339'
    ]
}


def seed(c, hash_password):
    """Insert sample data if the database is empty."""
    if c.execute('select 1 from users').fetchone():
        return
    c.execute("insert into users(name,email,pw,role) values('Store Admin','admin@jewels.com',?, 'admin')", (hash_password('Admin@123'),))
    c.execute("insert into users(name,email,pw) values('Test Customer','customer@test.com',?)", (hash_password('Test@123'),))
    for slug, (name, blurb, items) in SEED.items():
        cid = c.execute('insert into categories(name,slug,blurb) values(?,?,?)', (name, slug, blurb)).lastrowid
        for i, (n, d, p, w) in enumerate(items, 1):
            c.execute('insert into products(category_id,name,description,price,stock,weight,images) values(?,?,?,?,?,?,?)',
                      (cid, n, d, p, 10, w, json.dumps([PHOTO_SETS[slug][(i - 1 + j) % 3] for j in range(3)])))
