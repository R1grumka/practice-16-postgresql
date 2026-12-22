CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  name VARCHAR(50) NOT NULL,
  email VARCHAR(100) UNIQUE,
  created_at TIMESTAMP DEFAULT now()
);

INSERT INTO users (name, email) VALUES
('Иван', 'ivan@example.com'),
('Алексей', 'alex@example.com');

SELECT * FROM users;
