from flask import Flask, render_template, request
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# Örnek eğitim verisi: [Metrekare, Oda Sayısı, Bina Yaşı]
X = np.array([
    [60, 1, 15],
    [75, 2, 10],
    [90, 2, 5],
    [110, 3, 20],
    [120, 3, 8],
    [140, 3, 2],
    [160, 4, 12],
    [180, 4, 5],
    [200, 5, 1],
    [220, 5, 7],
])

# Örnek fiyatlar (TL)
y = np.array([
    1_450_000,
    1_950_000,
    2_600_000,
    2_500_000,
    3_200_000,
    4_100_000,
    4_000_000,
    5_100_000,
    6_200_000,
    6_500_000,
])

model = LinearRegression()
model.fit(X, y)

@app.route("/", methods=["GET", "POST"])
def index():
    tahmin = None
    m2_fiyat = None
    if request.method == "POST":
        m2 = float(request.form["m2"])
        oda = int(request.form["oda"])
        yas = int(request.form["yas"])
        girdi = np.array([[m2, oda, yas]])
        sonuc = model.predict(girdi)[0]
        tahmin = f"{int(max(sonuc, 0)):,}".replace(",", ".")
        m2_fiyat = f"{int(max(sonuc, 0) / m2):,}".replace(",", ".")
    return render_template("index.html", tahmin=tahmin, m2_fiyat=m2_fiyat)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)