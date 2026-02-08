from app.config.db import get_db_connection

class ZapatillaRepository:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM zapatillas ORDER BY id")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result
    
    @staticmethod
    def find_by_id(zapatilla_id: int):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM zapatillas WHERE id = %s", (zapatilla_id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result
    
    @staticmethod
    def insert(zapatilla):
        conn = get_db_connection()
        cursor = conn.cursor()
        sql = """
            INSERT INTO zapatillas (marca, modelo, talla, color, precio, stock)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (
            zapatilla.marca,
            zapatilla.modelo,
            zapatilla.talla,
            zapatilla.color,
            zapatilla.precio,
            zapatilla.stock
        ))
        conn.commit()
        cursor.close()
        conn.close()
    
    @staticmethod
    def update(zapatilla_id: int, zapatilla):
        conn = get_db_connection()
        cursor = conn.cursor()
        sql = """
            UPDATE zapatillas 
            SET marca=%s, modelo=%s, talla=%s, color=%s, precio=%s, stock=%s
            WHERE id=%s
        """
        cursor.execute(sql, (
            zapatilla.marca,
            zapatilla.modelo,
            zapatilla.talla,
            zapatilla.color,
            zapatilla.precio,
            zapatilla.stock,
            zapatilla_id
        ))
        conn.commit()
        filas_afectadas = cursor.rowcount
        cursor.close()
        conn.close()
        return filas_afectadas
    
    @staticmethod
    def delete(zapatilla_id: int):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM zapatillas WHERE id = %s", (zapatilla_id,))
        conn.commit()
        filas_afectadas = cursor.rowcount
        cursor.close()
        conn.close()
        return filas_afectadas