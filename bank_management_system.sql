CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INTEGER NOT NULL,
    phone VARCHAR(10) UNIQUE NOT NULL,
    address TEXT
);

CREATE TABLE accounts (
    account_number BIGSERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(customer_id),
    account_type VARCHAR(30),
    balance NUMERIC(12,2) DEFAULT 0
);

CREATE TABLE transactions (
    transaction_id SERIAL PRIMARY KEY,
    account_number BIGINT REFERENCES accounts(account_number),
    transaction_type VARCHAR(20),
    amount NUMERIC(12,2),
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

select * from customers;
select * from accounts;
select * from transactions;

update accounts
set acc

