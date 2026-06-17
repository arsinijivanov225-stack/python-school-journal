import requests
import time
import unittest

SERVER_URL = "http://127.0.0.1:5050"

class SchoolJournalE2E(unittest.TestCase):
    def test_full_scenario(self):
        print("\n[E2E] Начинаю сквозной тест сценария...")
        
        # 1. Тест авторизации
        login_data = {"username": "admin", "password": "admin"}
        resp = requests.post(f"{SERVER_URL}/login", json=login_data)
        self.assertEqual(resp.status_code, 200, "Сервер должен пустить админа")
        print("[E2E] 1. Авторизация пройдена успешно.")

        # 2. Создание ученика
        new_student = {"full_name": "Тестовый Сквозной", "class_name": "11Я"}
        resp = requests.post(f"{SERVER_URL}/students", json=new_student)
        self.assertEqual(resp.status_code, 200)
        sid = resp.json().get("id")
        self.assertIsNotNone(sid, "ID нового ученика должен вернуться")
        print(f"[E2E] 2. Ученик создан (ID: {sid}).")

        # 3. Поиск и фильтрация
        resp = requests.get(f"{SERVER_URL}/students", params={"filter": "Сквозной"})
        students = resp.json()
        found = any(s['id'] == sid for s in students)
        self.assertTrue(found, "Ученик должен быть найден по фильтру")
        print("[E2E] 3. Поиск с фильтром работает корректно.")

        # 4. Удаление
        resp = requests.delete(f"{SERVER_URL}/students/{sid}")
        self.assertEqual(resp.status_code, 200)
        print("[E2E] 4. Ученик успешно удален.")

        # Проверка удаления
        resp = requests.get(f"{SERVER_URL}/students", params={"filter": "Сквозной"})
        self.assertEqual(len(resp.json()), 0, "Список должен быть пуст после удаления")
        print("[E2E] Тест завершен: вся цепочка действий подтверждена.")

if __name__ == "__main__":
    print("--- ЗАПУСК СКВОЗНЫХ ТЕСТОВ ---")
    print("Убедитесь, что сервер (server.py) запущен на порту 5050!")
    unittest.main()
