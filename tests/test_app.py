import os
import tempfile
import unittest


class InvoiceBillingSystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.database_file = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        cls.database_file.close()
        os.environ["DATABASE_URL"] = "sqlite:///" + cls.database_file.name
        os.environ["SECRET_KEY"] = "test-secret"

        from app import app, db

        cls.app = app
        cls.db = db

    @classmethod
    def tearDownClass(cls):
        with cls.app.app_context():
            cls.db.engine.dispose()
        os.unlink(cls.database_file.name)

    def setUp(self):
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()
        with self.app.app_context():
            self.db.drop_all()
            self.db.create_all()

    def test_home_and_company_pages(self):
        home = self.client.get("/")
        self.assertEqual(home.status_code, 200)

        company = self.client.post("/company", data={
            "company_name": "Example Pvt Ltd",
            "email": "billing@example.com",
            "phone": "1234567890",
            "address": "Example Address",
            "gst": "29ABCDE1234F1Z5",
        })
        self.assertEqual(company.status_code, 200)
        self.assertIn(b"Example Pvt Ltd", company.data)

    def test_company_profile_can_be_updated(self):
        self.client.post("/company", data={
            "company_name": "First Name",
            "email": "first@example.com",
            "phone": "111",
            "address": "Address",
            "gst": "GST",
        })
        response = self.client.post("/company", data={
            "company_name": "Updated Name",
            "email": "updated@example.com",
            "phone": "222",
            "address": "New Address",
            "gst": "NEWGST",
        })
        self.assertIn(b"Updated Name", response.data)

    def test_create_customer_product_and_invoice(self):
        customer = self.client.post("/customers", data={
            "name": "Test Customer",
            "email": "customer@example.com",
            "phone": "9876543210",
            "address": "Customer Address",
            "gst": "GST123",
        })
        self.assertEqual(customer.status_code, 200)

        product = self.client.post("/products", data={
            "name": "Test Product",
            "description": "A test product",
            "price": "100",
            "tax_percent": "18",
        })
        self.assertEqual(product.status_code, 200)

        invoice = self.client.post("/invoices", data={
            "invoice_number": "INV-TEST-001",
            "customer_id": "1",
            "status": "Pending",
            "date_created": "2026-12-26",
            "product_id[]": "1",
            "quantity[]": "2",
            "price[]": "100",
            "tax_percent[]": "18",
        })
        self.assertEqual(invoice.status_code, 200)
        self.assertIn(b"Invoice created successfully!", invoice.data)

    def test_delete_invoice(self):
        self.client.post("/customers", data={"name": "Test Customer"})
        self.client.post("/products", data={
            "name": "Test Product",
            "price": "50",
            "tax_percent": "5",
        })
        self.client.post("/invoices", data={
            "invoice_number": "INV-DELETE",
            "customer_id": "1",
            "product_id[]": "1",
            "quantity[]": "1",
            "price[]": "50",
            "tax_percent[]": "5",
        })
        response = self.client.post("/invoices/1/delete")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Invoice deleted successfully!", response.data)


if __name__ == "__main__":
    unittest.main()
