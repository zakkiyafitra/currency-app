import os
import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request

load_dotenv()

app = Flask(__name__)

currency_names = {
    "USD": "Amerika Serikat",
    "EUR": "Uni Eropa",
    "GBP": "Inggris",
    "JPY": "Jepang",
    "IDR": "Indonesia",
    "SGD": "Singapura",
    "MYR": "Malaysia",
    "THB": "Thailand",
    "PHP": "Filipina",
    "VND": "Vietnam",
    "KRW": "Korea Selatan",
    "CNY": "China",
    "AUD": "Australia",
    "CAD": "Kanada",
    "CHF": "Swiss",
    "ZAR": "Afrika Selatan"
}

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    rate = None
    error = None

    if request.method == "POST":

        from_currency = request.form.get("from_currency")
        to_currency = request.form.get("to_currency")

        try:
            amount = float(request.form.get("amount"))
        except:
            amount = 0
            error = "Nominal harus berupa angka"

        if not error:
            try:

                api_url = os.getenv("API_URL")

                response = requests.get(
                    f"{api_url}/{from_currency}"
                )

                data = response.json()

                if "rates" not in data:
                    error = "Data kurs tidak ditemukan"

                elif to_currency not in data["rates"]:
                    error = "Mata uang tujuan tidak tersedia"

                else:
                    rate = data["rates"][to_currency]
                    result = amount * rate

            except Exception as e:
                error = str(e)

    return render_template(
        "index.html",
        currencies=currency_names,
        result=result,
        rate=rate,
        error=error
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)