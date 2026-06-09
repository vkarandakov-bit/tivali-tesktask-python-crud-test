import pytest


class TestPosts:
    """
    Класс для тестов, связанных с постами.
    """
    @pytest.mark.parametrize("post_id", [1, 2])

    def test_get_post(self, api_session, base_url, post_id):
        """Тест получения существующего поста (GET)."""
        post_id = 1
        response = api_session.get(f"{base_url}/posts/{post_id}", timeout=10)

        assert response.status_code == 200, f"Ожидался статус-код 200 OK, получен {response.status_code}"

        data = response.json()
        expected_keys = {"userId", "id", "title", "body"}
        assert expected_keys.issubset(data.keys()), \
            "Структура JSON-ответа не соответствует, нет ключей или другие ключи:{data.keys()}"

        assert data["id"] == post_id, f"ID содержимое данных не соответствует:{data["id"]} не равно {post_id} "


    @pytest.mark.parametrize("title, body, expected_status", [
        ("Тестовый заголовок", "Тестовое содержание", 201),
        ("Еще тестовый заголовок", "Еще одно тестовое содержание", 201),])

    def test_create_post(self, api_session, base_url, title, body, expected_status):
        """Тест создания нового поста (POST)"""
        payload = {
            "title": title,
            "body": body,
            "userId": 1
        }
        response = api_session.post(f"{base_url}/posts", json=payload, timeout=10)

        assert response.status_code == expected_status, f"Ожидался статус-код 201 Created, получен {response.status_code}"
        data = response.json()

        assert "id" in data
        assert data["title"] == title, f"Заголовок не соответствует, постили {title}, записан {data["title"]}"
        assert data["body"] == body, f"Содержание не соответствует ,постили {body}, записан {data["body"]}"


    @pytest.mark.parametrize("post_id, new_title, new_body", [
        (1, "Обновляем тестовый заголовок", "Обновляем тестовое содержимое"),
        (2, "Обновляем еще тестовый заголовок", "Обновляем еще тестовое содержимое")
    ])

    def test_update_post(self, api_session, base_url, post_id, new_title, new_body):
        """Тест обновления поста (PUT)"""
        payload = {
            "id": post_id,
            "title": new_title,
            "body": new_body,
            "userId": 1
        }
        response = api_session.put(f"{base_url}/posts/{post_id}", json=payload, timeout=10)

        assert response.status_code == 200,f"Ожидался статус-код 200 OK, получен {response.status_code}"
        data = response.json()
        assert data["title"] == new_title,f"Заголовок не соответствует, постили {new_title}, записан {data["title"]}"
        assert data["body"] == new_body, f"Содержание не соответствует ,постили {new_body}, записан {data["body"]}"


    def test_delete_post(self, api_session, base_url):
        """Тест удаления поста (DELETE)."""
        post_id = 1
        response = api_session.delete(f"{base_url}/posts/{post_id}", timeout=10)

        assert response.status_code == 200, f"Ожидался статус-код 200 OK, получен {response.status_code}"
        assert response.json() == {}, f"Ожидался пустой JSON-ответ при удалении, получен {response.json()}"

    def test__post_negative(self, api_session, base_url):
        """Негативный тест: попытка получения несуществующего поста.           """
        post_id = 99999
        response = api_session.get(f"{base_url}/posts/{post_id}", timeout=10)

        assert response.status_code == 404, f"Ожидался статус-код 404 Not Found, получили:{response.status_code}"