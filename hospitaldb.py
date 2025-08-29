import sqlite3

def create_database():
    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()
    
    # Create patients table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        patient_reg_num TEXT UNIQUE,
        phone TEXT,
        email TEXT,
        address TEXT,
        blood_group TEXT,
        genotype TEXT,
        allergies TEXT,
        username TEXT UNIQUE,
        password TEXT
    )
    ''')
    
    # Create staff table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS staff (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        staff_id TEXT UNIQUE,
        phone TEXT,
        email TEXT,
        address TEXT,
        staff_type TEXT,
        category TEXT,
        salary REAL,
        shift TEXT,
        additional_info TEXT,
        username TEXT UNIQUE,
        password TEXT
    )
    ''')
    
    # Create medical_records table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS medical_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_reg_num TEXT,
        doctor_name TEXT,
        diagnosis TEXT,
        treatment TEXT,
        record_date TEXT,
        FOREIGN KEY (patient_reg_num) REFERENCES patients (patient_reg_num)
    )
    ''')
    
    conn.commit()
    conn.close()
    print("Database setup completed successfully!")

if __name__ == "__main__":
    create_database()
