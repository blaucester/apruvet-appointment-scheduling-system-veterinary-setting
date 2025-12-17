import mysql.connector


class LoginModel:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.DB_HOST = 'localhost'
        self.DB_USER = 'root'
        self.DB_PASSWORD = ''
        self.DB_NAME = 'apruvetdb'

    def connect_db(self):
        try:
            if self.cursor:
                self.cursor.close()
            if self.conn:
                self.conn.close()

            self.conn = mysql.connector.connect(
                host=self.DB_HOST,
                user=self.DB_USER,
                password=self.DB_PASSWORD,
                database=self.DB_NAME,
                autocommit=True
            )
            self.cursor = self.conn.cursor()
            print(f"Connected to '{self.DB_NAME}' database")
            return True

        except mysql.connector.Error as e:
            print(f"Error connecting to database: {e}")
            self.conn = None
            self.cursor = None
            return False

    def check_login(self, username, password):
        if not self.conn or not self.conn.is_connected():
            if not self.connect_db():
                return False, None, None

        query = """
        SELECT s.staff_ID, s.role, s.is_active 
        FROM login_cred l 
        INNER JOIN staff s ON l.staff_ID = s.staff_ID 
        WHERE l.username = %s AND l.password = %s
        """

        try:
            self.cursor.execute(query, (username, password))
            result = self.cursor.fetchone()

            if result:
                staff_id = result[0]
                role_found = result[1]
                is_active = result[2]

                if not is_active:
                    return False, "inactive", staff_id

                return True, role_found, staff_id
            return False, None, None

        except mysql.connector.Error as e:
            print(e)
            return False, None, None