#!/usr/bin/env python3
"""
数据库结构更新脚本
添加新字段：free_uses, is_monthly_member, balance
"""
import sqlite3
import os

def update_database_structure():
    """更新数据库结构"""
    db_path = "lesson.db"
    
    if not os.path.exists(db_path):
        print("数据库文件不存在")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # 检查字段是否已存在
        cursor.execute("PRAGMA table_info(users)")
        columns = [column[1] for column in cursor.fetchall()]
        
        print("当前字段:", columns)
        
        # 添加新字段
        if "free_uses" not in columns:
            cursor.execute("ALTER TABLE users ADD COLUMN free_uses INTEGER DEFAULT 5")
            print("添加字段 free_uses")
        
        if "is_monthly_member" not in columns:
            cursor.execute("ALTER TABLE users ADD COLUMN is_monthly_member BOOLEAN DEFAULT 0")
            print("添加字段 is_monthly_member")
        
        if "balance" not in columns:
            cursor.execute("ALTER TABLE users ADD COLUMN balance DECIMAL(10,2) DEFAULT 0.00")
            print("添加字段 balance")
        
        # 更新现有用户的免费次数
        cursor.execute("UPDATE users SET free_uses = 5 WHERE free_uses IS NULL")
        print("更新现有用户的免费次数")
        
        conn.commit()
        print("数据库结构更新完成")
        
    except Exception as e:
        print(f"更新数据库结构时出错: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    update_database_structure()