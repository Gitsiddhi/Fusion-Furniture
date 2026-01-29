#!/usr/bin/env python3
"""Quick database check"""
import pymysql
from config import DevelopmentConfig

try:
    connection = pymysql.connect(
        host=DevelopmentConfig.MYSQL_HOST,
        user=DevelopmentConfig.MYSQL_USER,
        password=DevelopmentConfig.MYSQL_PASSWORD,
        database=DevelopmentConfig.MYSQL_DB
    )
    
    with connection.cursor() as cursor:
        cursor.execute("SELECT id, name, category, image_url FROM products LIMIT 10")
        products = cursor.fetchall()
        
        print(f"\n{'='*100}")
        print(f"Total Products Found: {len(products)}")
        print(f"{'='*100}\n")
        
        for product in products:
            print(f"ID: {product[0]}")
            print(f"Name: {product[1]}")
            print(f"Category: {product[2]}")
            print(f"Image URL: {product[3]}")
            print("-" * 100)
    
    connection.close()
    print("\n✓ Database connection successful!")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
