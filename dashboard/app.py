from flask import Flask
from flask import render_template
import pandas as pd
import glob

app = Flask(__name__)


def latest_csv(folder):

    files = glob.glob(f"{folder}/part*.csv")

    if not files:
        return pd.DataFrame()

    return pd.read_csv(files[-1])


@app.route("/")
def home():

    try:
        status_df = latest_csv("../output/status_counts")

        url_df = latest_csv("../output/top_urls")

        ip_df = latest_csv("../output/top_ips")

        status_table = status_df.to_html()

        url_table = url_df.to_html()

        ip_table = ip_df.to_html()

    except Exception as e:

        status_table = str(e)

        url_table = ""

        ip_table = ""

    return render_template(
        "index.html", status_table=status_table, url_table=url_table, ip_table=ip_table
    )


if __name__ == "__main__":

    app.run(debug=True)