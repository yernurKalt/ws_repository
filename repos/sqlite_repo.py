import sqlite3


class SqliteRepo:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn
        self.cur = conn.cursor()

    def save(self, data: dict) -> None:
        try:
            self.cur.execute(
                "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
                (data["name"], data["email"], data["age"])
            )
            self.conn.commit()
        except sqlite3.Error as error:
            print("Error occured during saving the user:", error)
    
    def find_by_email(self, email: str) -> dict | None:
        result = None
        try:
            self.cur.execute(
                "SELECT * FROM users WHERE email=?",
                (email,)
            )
            result = self.cur.fetchone()
            
        except sqlite3.Error as error:
            print(f"Error has occured {error}")
        return {"name": result[0], "email": result[1], "age": result[2]} if result is not None else None
        
    def _close(self):
        self.cur.close()
        self.conn.close()