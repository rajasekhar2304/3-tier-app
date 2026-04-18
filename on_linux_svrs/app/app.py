from flask import Flask, request, jsonify
import pyodbc
from flask_cors import CORS
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

app = Flask(__name__)
CORS(app)

server = '10.48.3.4' # please use the private IP of DB server
database = 'EmployeeDB'
username = 'sa'
password = 'StrongPassword123!'


# key_vault_url = "https://grs-dev-keyvault.vault.azure.net/"

# credential = DefaultAzureCredential()
# client = SecretClient(vault_url=key_vault_url, credential=credential)

# username = client.get_secret("db-username").value
# password = client.get_secret("db-password").value

def get_connection():
    return pyodbc.connect(
        'DRIVER={ODBC Driver 18 for SQL Server};'
        f'SERVER={server};'
        f'DATABASE={database};'
        f'UID={username};'
        f'PWD={password};'
        'Encrypt=no;'
    )

@app.route('/employees', methods=['GET'])
def get_employees():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, role FROM Employees")
        rows = cursor.fetchall()

        employees = []
        for row in rows:
            employees.append({
                "id": row[0],
                "name": row[1],
                "role": row[2]
            })

        return jsonify(employees)

    except Exception as e:
        return {"error": str(e)}, 500

@app.route('/employees', methods=['POST'])
def add_employee():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO Employees (name, role) VALUES (?,?)",
        data['name'],
        data['role']
    )
    conn.commit()

    return {"message": "Employee added"}, 201

@app.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE Employees SET name=?, role=? WHERE id=?",
        data['name'],
        data['role'],
        id
    )
    conn.commit()

    return {"message": "Employee updated"}

@app.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Employees WHERE id=?", (id,))
    conn.commit()

    return {"message": "Employee deleted"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)