# Импорт класса Request из файла кастомных API запросов
import json

from gm_api_requests import GMRequest


class Test:
    def __init__(self):
        # Задание базовых переменных для использования в методах
        self.request = GMRequest()
        self.place_ids = []

    def test_delete_location_by_place_id_file(self, file_path, new_file_path):
        # Создание 5-ти локаций и их загрузка в файл
        self.create_location_in_file(file_path)
        print()
        # Удаление локаций с чётным номером из списка в файле
        self.delete_location_by_place_id_with_file(file_path)
        print()
        # Добавление неудалённых (существующих) локаций в новый файл
        self.add_new_locations_in_file(new_file_path)
        print(f"\nВсе тесты успешно пройдены!")

    def create_location_in_file(self, file_path):
        for i in range(5):
            response = self.request.post_location()

            # Проверка ответа POST-запроса
            assert response.status_code == 200, (f"Ошибка! Ожидался статус код: 200, "
                                                 f"получен: {response.status_code}")

            assert response.json().get('status') == 'OK', f"Ошибка! Ожидался статус: 'OK'"

            self.place_ids.append(response.json()['place_id'])

            print(f"[{i + 1}] Создано: {response.json()['place_id']}")

        with open(file_path, 'w', encoding='UTF-8') as f:
            json.dump(self.place_ids, f, indent=2)

    def delete_location_by_place_id_with_file(self, file_path):
        with open(file_path, 'r', encoding='UTF-8') as f:
            loaded_ids = json.load(f)  # Создание списка place_id из данных файла

        for i, place_id in enumerate(loaded_ids):
            if i & 1:  # Выбор элементов с нечётным индексом (1, 3)
                print(f"[{i + 1}] Удаляем: {place_id}")

                # Вызов Delete-запроса с указание place_id
                delete_response = self.request.delete_location_by_place_id(place_id)

                # Обработка разных статусов ответа
                if delete_response.status_code == 200:
                    assert delete_response.json().get('status') == 'OK', f"Ошибка! Ожидался статус: 'OK'"
                    print(f"Удалено успешно")

                elif delete_response.status_code == 404:
                    print(f"Place_id {place_id} - Не найден")

    def add_new_locations_in_file(self, file_path):
        # Создание списка для загрузки в файл
        loading_ids = []

        for place_id in self.place_ids:
            # Получение статус кода от Get-запроса с указанием place_id
            get_response = self.request.get_location_by_place_id(place_id)
            
            # Добавление place_id в список в случае успешного нахождения локации в БД
            if get_response.status_code == 200:
                loading_ids.append(place_id)
                print(place_id, "Добавлен в новый файл")
            elif get_response.status_code == 404:
                print(place_id, "Не найден")

        # Загрузка списка в файл
        with open(file_path, 'w', encoding='UTF-8') as f:
            json.dump(loading_ids, f, indent=2)


if __name__ == '__main__':
    # Вызов метода теста работы Delete-запроса
    Test().test_delete_location_by_place_id_file('.\\place_id.json', '.\\new_place_id.json')
