import os
import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request

load_dotenv()

app = Flask(__name__)

currency_names = {
    "AED":"United Arab Emirates",
    "AFN":"Afghanistan",
    "ALL":"Albania",
    "AMD":"Armenia",
    "ARS":"Argentina",
    "AUD":"Australia",
    "AZN":"Azerbaijan",
    "BDT":"Bangladesh",
    "BHD":"Bahrain",
    "BND":"Brunei",
    "BRL":"Brazil",
    "CAD":"Canada",
    "CHF":"Switzerland",
    "CLP":"Chile",
    "CNY":"China",
    "CZK":"Czech Republic",
    "DKK":"Denmark",
    "EGP":"Egypt",
    "EUR":"Euro",
    "GBP":"United Kingdom",
    "HKD":"Hong Kong",
    "HUF":"Hungary",
    "IDR":"Indonesia",
    "ILS":"Israel",
    "INR":"India",
    "IQD":"Iraq",
    "IRR":"Iran",
    "JPY":"Japan",
    "KHR":"Cambodia",
    "KRW":"South Korea",
    "KWD":"Kuwait",
    "LAK":"Laos",
    "LKR":"Sri Lanka",
    "MMK":"Myanmar",
    "MNT":"Mongolia",
    "MXN":"Mexico",
    "MYR":"Malaysia",
    "NGN":"Nigeria",
    "NOK":"Norway",
    "NPR":"Nepal",
    "NZD":"New Zealand",
    "OMR":"Oman",
    "PHP":"Philippines",
    "PKR":"Pakistan",
    "PLN":"Poland",
    "QAR":"Qatar",
    "RUB":"Russia",
    "SAR":"Saudi Arabia",
    "SEK":"Sweden",
    "SGD":"Singapore",
    "THB":"Thailand",
    "TRY":"Turkey",
    "TWD":"Taiwan",
    "UAH":"Ukraine",
    "USD":"United States",
    "VND":"Vietnam",
    "ZAR":"South Africa"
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