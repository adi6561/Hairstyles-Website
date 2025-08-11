from flask import Flask, render_template
import sqlite3  # Used to connect to the database

app = Flask(__name__)  # Create the Flask app

# Home page
@app.route('/')
def home():
    return render_template('home.html', title='HOME')

# About me page
@app.route('/me')
def me():
    title = 'ME'
    return render_template('me.html', title=title)

@app.route('/all_hairstyles')
def all_hairstyles():
    conn = sqlite3.connect('Hairstyles.db')
    cur = conn.cursor()
    cur.execute("""
        SELECT h.hairstyle_id, h.hairstyle_name, i.image_url
        FROM Hairstyles h
        LEFT JOIN Images i ON i.image_id = h.image_id
    """)
    hairstyles = cur.fetchall()
    conn.close()

    # Clean image paths (remove 'static/images/' if it's included in the DB)
    cleaned_hairstyles = []
    for h in hairstyles:
        image_filename = h[2].replace("static/images/", "") if h[2] else None
        cleaned_hairstyles.append((h[0], h[1], image_filename))

    return render_template('all_hairstyles.html', hairstyles=cleaned_hairstyles)


@app.route("/hairstyle/<int:id>")
def hairstyle(id):
    conn = sqlite3.connect('Hairstyles.db')
    cur = conn.cursor()
    cur.execute("""
        SELECT h.hairstyle_id, h.hairstyle_name, h.hairstyle_length, i.image_url
        FROM Hairstyles h
        LEFT JOIN Images i ON i.image_id = h.image_id
        WHERE h.hairstyle_id = ?
    """, (id,))
    hairstyle = cur.fetchone()
    conn.close()

    # Fix image path (remove 'static/images/' if it's included)
    if hairstyle and hairstyle[3]:
        filename = hairstyle[3].replace("static/images/", "")
        hairstyle = (hairstyle[0], hairstyle[1], hairstyle[2], filename)

    if hairstyle:
        title = 'Hairstyle - ' + str(hairstyle[1])
        return render_template('hairstyles.html', title=title, hairstyle=hairstyle)
    else:
        return "Hairstyle not found", 404


# Start the app
if __name__ == '__main__':
    app.run(debug=True)
