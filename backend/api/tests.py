from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from .models import Transaction


class IsolationTests(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user("alice", password="MonMotDePasse123!")
        self.bob = User.objects.create_user("bob", password="MonMotDePasse123!")
        self.tx = Transaction.objects.create(owner=self.alice, text="Privé", amount="-10.00")

    def test_sans_connexion(self):
        self.assertEqual(self.client.get("/api/transactions/").status_code, 403)

    def test_chacun_voit_les_siennes(self):
        self.client.force_authenticate(self.alice)
        self.assertEqual(len(self.client.get("/api/transactions/").data), 1)
        self.client.force_authenticate(self.bob)
        self.assertEqual(len(self.client.get("/api/transactions/").data), 0)

    def test_bob_ne_peut_pas_toucher_a_la_transaction_d_alice(self):
        self.client.force_authenticate(self.bob)
        self.assertEqual(self.client.get(f"/api/transactions/{self.tx.id}/").status_code, 404)
        self.assertEqual(self.client.delete(f"/api/transactions/{self.tx.id}/").status_code, 404)

    def test_l_owner_est_mis_automatiquement(self):
        self.client.force_authenticate(self.bob)
        res = self.client.post("/api/transactions/", {"text": "Café", "amount": "-3.00"}, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertEqual(Transaction.objects.get(text="Café").owner, self.bob)