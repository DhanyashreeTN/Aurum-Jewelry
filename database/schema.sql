create table if not exists users(id integer primary key, name text, email text unique, pw text, role text default 'customer', created text default current_timestamp);
create table if not exists sessions(token text primary key, user_id integer references users(id));
create table if not exists categories(id integer primary key, name text unique, slug text unique, blurb text);
create table if not exists products(id integer primary key, category_id integer references categories(id), name text, description text, price real, stock integer, weight text, images text default '[]', created text default current_timestamp);
create table if not exists wishlist(user_id integer, product_id integer references products(id) on delete cascade, primary key(user_id, product_id));
create table if not exists orders(id integer primary key, user_id integer references users(id), total real, status text default 'Placed', payment text, address text, phone text, created text default current_timestamp);
create table if not exists order_items(id integer primary key, order_id integer references orders(id), product_id integer, name text, price real, qty integer);
