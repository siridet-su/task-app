from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__, static_folder='../frontend', static_url_path='/')

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        database=os.environ.get("DB_NAME", "crud_db"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASS", "password")
    )

# สร้าง Table อัตโนมัติเมื่อเริ่มแอป
with app.app_context():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id SERIAL PRIMARY KEY,
            title VARCHAR(100) NOT NULL,
            detail TEXT
        );
    ''')
    conn.commit()
    cur.close()
    conn.close()

# เสิร์ฟไฟล์ HTML
@app.route('/')
def index():
    return app.send_static_file('index.html')

# --- CRUD API ---
@app.route('/api/items', methods=['GET'])
def get_items():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT id, title, detail FROM items ORDER BY id DESC;')
    items = [{'id': row[0], 'title': row[1], 'detail': row[2]} for row in cur.fetchall()]
    cur.close(); conn.close()
    return jsonify(items)

@app.route('/api/items', methods=['POST'])
def add_item():
    data = request.json
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO items (title, detail) VALUES (%s, %s) RETURNING id;', (data['title'], data['detail']))
    conn.commit(); cur.close(); conn.close()
    return jsonify({"message": "Created successfully"}), 201

@app.route('/api/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    data = request.json
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('UPDATE items SET title = %s, detail = %s WHERE id = %s;', (data['title'], data['detail'], item_id))
    conn.commit(); cur.close(); conn.close()
    return jsonify({"message": "Updated successfully"})

@app.route('/api/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM items WHERE id = %s;', (item_id,))
    conn.commit(); cur.close(); conn.close()
    return jsonify({"message": "Deleted successfully"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)