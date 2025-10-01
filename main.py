
from flask import Flask, render_template, request, redirect, url_for, session
from datetime import timedelta
import json
import random

app = Flask(__name__)
app.secret_key = "vinfast-demo-secret"
app.permanent_session_lifetime = timedelta(hours=2)

RFID_CODE = "ALN-9962H9-10079AUI"  # fixed code from screenshot

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["user"] = request.form.get("phone") or "Nguyễn Văn A"
        session["rfid"] = RFID_CODE
        return redirect(url_for("bms_tracking"))
    return render_template("login.html", rfid=RFID_CODE)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/bms")
def bms_tracking():
    if "user" not in session:
        return redirect(url_for("login"))
    init_data = {
        "capacity_kwh": 37.23,
        "percent": 90,
        "cycles": 2536,
        "bms_temp": 26,
        "pack_temp": 26,
        "soh_capacity": "0.3/1",
        "soh_resistance": "1.7/2",
        "aging": 36,
        "rfid": session.get("rfid", RFID_CODE),
        "user": session.get("user", "A")
    }
    return render_template("bms.html", data=init_data)

@app.route("/map")
def map_page():
    if "user" not in session:
        return redirect(url_for("login"))
    coords = {
        # Thuongmai University (Hà Nội)
        "thuongmai": [21.036034, 105.775126],
        # Approx for "Số 8 Phạm Hùng"
        "so8_pham_hung": [21.0129, 105.7800],
        "others": [
            {"name": "Điểm đổi pin A", "coord": [21.0051, 105.7872]},
            {"name": "Điểm đổi pin B", "coord": [21.0182, 105.7865]},
            {"name": "Điểm bảo dưỡng C", "coord": [21.0089, 105.7968]},
            {"name": "Đại lý D", "coord": [21.0194, 105.7755]}
        ]
    }
    # Add extra random, farther points (~3-6 km bbox)
    extras = []
    for i in range(50):
        lat = 21.0137 + random.uniform(-0.06, 0.06)
        lng = 105.7926 + random.uniform(-0.06, 0.06)
        extras.append({"name": f"Đại lý {i+1}", "coord": [lat, lng]})
    coords["others"].extend(extras)

    return render_template("map.html", coords=json.dumps(coords, ensure_ascii=False))
    
if __name__ == "__main__":
    app.run(debug=True)
