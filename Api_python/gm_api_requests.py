import requests


class GMRequest:
    def __init__(self):
        # Установка значений по умолчанию
        self.url = "https://rahulshettyacademy.com"
        self.post_resource = "/maps/api/place/add/json"
        self.get_resource = "/maps/api/place/get/json"
        self.delete_resource = "/maps/api/place/delete/json"
        self.key = "qaclick123"
        self.body = {
            "location":
                {
                    "lat": -38.383494,
                    "lng": 33.427362
                },
            "accuracy": 50,
            "name": "Frontline house",
            "phone_number": "(+91) 983 893 3937",
            "address": "29, side layout, cohen 09",
            "types": ["shoe park", "shop"],
            "website": "https://google.com",
            "language": "French-IN"
        }

    def post_location(self):
        # Получение ответа от Post-запроса по URL с указанием тела запроса
        return requests.post(url=self.url + self.post_resource + '?key=' + self.key, json=self.body)

    def get_location_by_place_id(self, place_id):
        # Указание параметров для обращения к конкретному элементу в БД
        params = {
            "key": self.key,
            "place_id": place_id
        }
        # Получение ответа от Get-запроса с указанием place_id
        return requests.get(url=self.url + self.get_resource, params=params)

    def delete_location_by_place_id(self, place_id):
        # Получение ответа от Delete-запроса с указанием place_id
        return requests.delete(
            url=self.url + self.delete_resource,
            params={'key': self.key},
            json={"place_id": place_id}
        )