import os
import pg8000.dbapi

# 從環境變數讀取密碼，如果沒設定則使用空字串或預設值(僅限本機測試)
DB_PASSWORD = os.getenv("DB_PASSWORD", "你的本機測試密碼") 

DB_CONFIG = {
    "host": "localhost",
    "database": "final_project",
    "user": "postgres",
    "password": DB_PASSWORD, 
    "port": 5432
}


def get_db_connection():
    conn = pg8000.dbapi.connect(**DB_CONFIG)
    cur = conn.cursor()
    # 確保自動尋找 public schema 內的表格
    cur.execute("SET search_path TO public;")
    return conn

def fetch_as_dict(cursor):
    """將 pg8000 回傳結果轉為 Dict 列表，方便前端取值"""
    if cursor.description is None: return []
    columns = [column[0] for column in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]