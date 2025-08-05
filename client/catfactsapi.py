import requests

class CatFactsAPI:

    def __init__(self):
        pass

    @staticmethod
    def get_cat_fact():

        url = "https://catfact.ninja/fact"

        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()

            return "#" + data['fact'].replace(':'," >") + "\n"

        else:
            return "#API not responding"

