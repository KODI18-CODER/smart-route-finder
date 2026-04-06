from flask import Flask, render_template, request, redirect, session
import sqlite3
import heapq
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'secret123'

# ---------------- GRAPH ----------------
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', 5), ('D', 10)],
    'C': [('E', 3)],
    'E': [('D', 4)],
    'D': []
}

# ---------------- DIJKSTRA ----------------
def dijkstra(graph, start):
    pq = [(0, start)]
    distances = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}

    distances[start] = 0

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node]:
            new_dist = current_dist + weight

            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                parent[neighbor] = current_node
                heapq.heappush(pq, (new_dist, neighbor))

    return distances, parent


# ---------------- PATH ----------------
def get_path(parent, target):
    path = []
    while target:
        path.append(target)
        target = parent[target]
    return path[::-1]


# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template('home.html')


# ---------------- SIGNUP ----------------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('signup.html')


# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        user = cursor.fetchone()

        conn.close()

        if user and check_password_hash(user[2], password):
            session['user'] = username
            return redirect('/dashboard')
        else:
            return "Invalid credentials"

    return render_template('login.html')


# ---------------- DASHBOARD ----------------
@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    # 🔒 Protect route
    if 'user' not in session:
        return redirect('/login')

    if request.method == 'POST':
        start = request.form['start'].upper()
        end = request.form['end'].upper()

        # Validate input
        if start not in graph or end not in graph:
            return render_template('dashboard.html', error="Invalid input")

        distances, parent = dijkstra(graph, start)

        # Check if path exists
        if distances[end] == float('inf'):
            return render_template('dashboard.html', error="No path found")

        path = get_path(parent, end)

        return render_template(
            'dashboard.html',
            path=path,
            distance=distances[end]
        )

    return render_template('dashboard.html')


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# ---------------- RUN ----------------
if __name__ == '__main__':
    #app.run(debug=True)
    app.run()