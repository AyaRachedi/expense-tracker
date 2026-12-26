# from rest_framework.test import APITestCase


# class AuthTests(APITestCase):
#     def test_register(self):
#         data = {
#             "username": "aya",
#             "email": "aya@example.com",
#             "password1": "MonMotDePasse123!",
#             "password2": "MonMotDePasse123!",
#         }
#         res = self.client.post("/api/auth/register/", data, format="json")
#         self.assertEqual(res.status_code, 201)
#         self.assertEqual(res.data["username"], "aya")

from django.contrib.auth.models import User
from rest_framework.test import APITestCase

PASSWORD = "MonMotDePasse123!"


class AuthTests(APITestCase):
    def setUp(self):
        # Un utilisateur déjà existant pour les tests de connexion
        self.user = User.objects.create_user(username="aya", password=PASSWORD, email="aya@example.com")

    # ---------- REGISTER ----------
    def test_register(self):
        data = {
            "username": "nina",
            "email": "nina@example.com",
            "password1": PASSWORD,
            "password2": PASSWORD,
        }
        res = self.client.post("/api/auth/register/", data, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["username"], "nina")
        self.assertTrue(User.objects.filter(username="nina").exists())

    def test_register_passwords_differents(self):
        data = {"username": "bob", "password1": PASSWORD, "password2": "autrechose"}
        res = self.client.post("/api/auth/register/", data, format="json")
        self.assertEqual(res.status_code, 400)
        self.assertIn("password2", res.data)
        self.assertFalse(User.objects.filter(username="bob").exists())

    def test_register_username_deja_pris(self):
        data = {"username": "aya", "password1": PASSWORD, "password2": PASSWORD}
        res = self.client.post("/api/auth/register/", data, format="json")
        self.assertEqual(res.status_code, 400)
        self.assertIn("username", res.data)

    def test_register_mot_de_passe_trop_faible(self):
        data = {"username": "sam", "password1": "123", "password2": "123"}
        res = self.client.post("/api/auth/register/", data, format="json")
        self.assertEqual(res.status_code, 400)

    # ---------- LOGIN ----------
    def test_login_ok(self):
        res = self.client.post(
            "/api/auth/login/", {"username": "aya", "password": PASSWORD}, format="json"
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data["username"], "aya")

    def test_login_mauvais_mot_de_passe(self):
        res = self.client.post(
            "/api/auth/login/", {"username": "aya", "password": "faux"}, format="json"
        )
        self.assertEqual(res.status_code, 401)

    def test_login_utilisateur_inconnu(self):
        res = self.client.post(
            "/api/auth/login/", {"username": "inconnu", "password": PASSWORD}, format="json"
        )
        self.assertEqual(res.status_code, 401)

    # ---------- ME ----------
    def test_me_sans_etre_connecte(self):
        res = self.client.get("/api/auth/me/")
        self.assertEqual(res.status_code, 403)

    def test_me_connecte(self):
        self.client.post("/api/auth/login/", {"username": "aya", "password": PASSWORD}, format="json")
        res = self.client.get("/api/auth/me/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data["username"], "aya")
        self.assertEqual(res.data["email"], "aya@example.com")

    # ---------- LOGOUT ----------
    def test_logout(self):
        self.client.post("/api/auth/login/", {"username": "aya", "password": PASSWORD}, format="json")
        self.assertEqual(self.client.get("/api/auth/me/").status_code, 200)

        res = self.client.post("/api/auth/logout/")
        self.assertEqual(res.status_code, 200)
        # Après la déconnexion, la session n'existe plus
        self.assertEqual(self.client.get("/api/auth/me/").status_code, 403)

    # ---------- CSRF ----------
    def test_csrf_renvoie_un_token(self):
        res = self.client.get("/api/auth/csrf/")
        self.assertEqual(res.status_code, 200)
        self.assertIn("csrfToken", res.data)