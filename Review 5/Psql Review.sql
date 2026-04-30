CREATE TABLE customers (
	customer_id SERIAL PRIMARY KEY,
	customer_name VARCHAR(100) NOT NULL,
	email VARCHAR(150) UNIQUE,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO customers(customer_name , email) VALUES 
('Ayush singh' , 'ayush@gmail.com'),
('ataharv singh' , 'ataharv@gmail.com'),
('piyush singh' , 'piyush@gmail.com');

select * from customers;


CREATE TABLE orders(
	order_id SERIAL PRIMARY KEY,
	customer_id INT,
	order_date DATE NOT NULL,
	order_status VARCHAR(20) CHECK (order_status IN ('created' , 'delivered' , 'cancelled')),

	CONSTRAINT fk_customer 
		FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE deleveries (
 delevery_id SERIAL PRIMARY KEY,
 order_id INT UNIQUE,
 delevery_date DATE NOT NULL,
 delivery_status VARCHAR(30) CHECK(delivery_status IN ('in_transist' , 'delivered')),

 CONSTRAINT fk_order_delevery 
 	FOREIGN KEY(order_id) REFERENCES orders(order_id)
);

CREATE TABLE cancellations (
	cancel_id SERIAL PRIMARY KEY,
	order_id INT UNIQUE,
	cancel_date DATE NOT NULL ,
	cancel_reason TEXT,

	CONSTRAINT fk_order_cancel 
		FOREIGN KEY(order_id) REFERENCES orders(order_id)
);



SELECT o.order_id,
c.customer_name,
o.order_date,
o.order_status
FROM orders o JOIN customers c  ON o.customer_id = c.customer_id;

--select all where order delivered
select * from orders where order_status = 'deleiverd';


--all the canceled order with the cancelled reason 
select o.order_id , o.order_date , c.cancel_reason
from orders o join cancellations c on o.order_id = c.order_id;

--total order per customer
select c.customer_name , COUNT(o.order_id) AS total_orders
FROM customers c
LEFT JOIN orders o 
on c.customer_id = o.customer_id group by c.customer_name

--order created but not delivered
SELECT * FROM orders where order_status = 'created';