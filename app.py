from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        length = float(request.form['length'])
        width = float(request.form['width'])
        height = float(request.form['height'])

        work_type = request.form.get('work_type')

        volume = length * width * height

        cement = sand = aggregate = 0

        if work_type == "concrete":
            cement = volume * 0.22
            sand = volume * 0.44
            aggregate = volume * 0.88

        elif work_type == "plaster":
            cement = volume * 0.20
            sand = volume * 0.80

        return render_template(
            'index.html',
            volume=volume,
            cement=cement,
            sand=sand,
            aggregate=aggregate
        )

    except Exception as e:
        return f"Error: {e}"

if __name__ == '__main__':
    app.run(debug=True)