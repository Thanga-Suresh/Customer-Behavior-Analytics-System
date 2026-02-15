-- Total sales by country
SELECT Country, SUM(TotalAmount) as TotalSales, COUNT(*) as TransactionCount
FROM transactions
GROUP BY Country
ORDER BY TotalSales DESC;

-- Monthly sales trend
SELECT strftime('%Y-%m', InvoiceDate) as Month, SUM(TotalAmount) as MonthlySales
FROM transactions
GROUP BY Month
ORDER BY Month;

-- Top 10 products by revenue
SELECT Description, SUM(TotalAmount) as Revenue, SUM(Quantity) as TotalQuantity
FROM transactions
GROUP BY Description
ORDER BY Revenue DESC
LIMIT 10;

-- Customer purchase summary
SELECT Customer_ID, COUNT(DISTINCT Invoice) as OrderCount, SUM(TotalAmount) as TotalSpent
FROM transactions
WHERE Customer_ID IS NOT NULL
GROUP BY Customer_ID
ORDER BY TotalSpent DESC
LIMIT 20;
