create table users (
  id SERIAL primary key,
  name VARCHAR(100) not null,
  wallet_balance DECIMAL(10, 2) not null
);

create table orders (
  queue_id SERIAL primary key,
  menu VARCHAR(100) not null,
  total_price DECIMAL(10, 2),
  status VARCHAR(20)
);

insert into
  users (name, wallet_balance)
values
  ('Somchai', 250.00),
  ('Suda', 180.00),
  ('Anan', 90.00);

insert into
  orders (menu, total_price, status)
values
  ('Pad Krapow', 50.00, 'Pending'),
  ('Noodle', 45.00, 'Pending'),
  ('Fried Rice', 55.00, 'Ready');

update orders
set
  status = 'Ready'
where
  status = 'Pending';

select
  *
from
  orders
where
  status = 'Pending';