import pymysql
import os

def get_connection():
    return pymysql.connect(
        host="192.168.0.54",
        user="root",
        password="wq1234@@",
        database="scene_frame",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )
