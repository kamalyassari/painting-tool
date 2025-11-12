from flask import Flask, render_template_string

app = Flask(__name__)

# HTML + JS template for painting
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Web Paint</title>
    <style>
        body { text-align: center; font-family: Arial; }
        canvas { border: 1px solid #000; cursor: crosshair; }
        .toolbar { margin: 10px; }
        button { margin-right: 5px; }
    </style>
</head>
<body>
    <h1>Web Paint</h1>
    <div class="toolbar">
        <button onclick="clearCanvas()">Clear</button>
        <label>Color: <input type="color" id="color" value="#000000"></label>
        <label>Size: <input type="number" id="size" value="5" min="1" max="50"></label>
    </div>
    <canvas id="canvas" width="800" height="600"></canvas>

    <script>
        const canvas = document.getElementById('canvas');
        const ctx = canvas.getContext('2d');
        let painting = false;

        canvas.addEventListener('mousedown', () => painting = true);
        canvas.addEventListener('mouseup', () => painting = false);
        canvas.addEventListener('mouseout', () => painting = false);

        canvas.addEventListener('mousemove', draw);

        function draw(e) {
            if (!painting) return;

            const color = document.getElementById('color').value;
            const size = document.getElementById('size').value;

            ctx.lineWidth = size;
            ctx.lineCap = 'round';
            ctx.strokeStyle = color;

            ctx.lineTo(e.offsetX, e.offsetY);
            ctx.stroke();
            ctx.beginPath();
            ctx.moveTo(e.offsetX, e.offsetY);
        }

        function clearCanvas() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

if __name__ == '__main__':
    print("Server running at http://127.0.0.1:5000")
    app.run(debug=True)
