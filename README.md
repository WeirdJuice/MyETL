ETL pipeline for extracting cryptocurrency market data from Binance API, transforming and validating it using Python and Pandas, and loading the resulting dataset into PostgreSQL.

Architechture:
Binance API
     ↓
   Extract
     ↓
Raw JSON
     ↓
 Transform (pandas)
     ↓
Validated data
     ↓
   Load (psycopg2)
     ↓
PostgreSQL

Technologies:
Python
Requests
Pandas
PostgreSQL
psycopg2
Git
docker

Installation:
Requirements:
Before starting the project, make sure you have installed:
- Git
- Docker
- Docker Compose
1. Clone the repository
git clone https://github.com/<your-username>/binance-etl.git
cd binance-etl
2. Configure environment variables
Create a .env file based on .env.example:
cp .env.example .env

Edit .env if necessary:
DB_NAME=binance_dwh
DB_USER=postgres
DB_PASSWORD=postgres
DB_PORT=5432

3. Build and run the project
Start the ETL pipeline with:
docker compose up --build