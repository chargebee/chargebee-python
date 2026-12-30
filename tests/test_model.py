import asyncio
import json
import unittest
from unittest.mock import patch

from .test_http_request import make_mock_client

customer = {"customer": {"id": "customer-1", "first_name": "John", "last_name": "Doe"}}


class ModelTest(unittest.TestCase):
    def test_serialization_reflects_mutated_subscription(self):
        from chargebee.models.subscription import SubscriptionResponse

        source = {"id": "sub-1", "plan_id": "old-plan", "quantity": 2}
        subscription = SubscriptionResponse.construct(source)
        subscription.plan_id = "new-plan"
        subscription.quantity = 0

        self.assertEqual(
            json.loads(str(subscription)),
            {"id": "sub-1", "plan_id": "new-plan", "quantity": 0},
        )
        self.assertEqual(subscription.to_dict(), json.loads(str(subscription)))
        self.assertEqual(source["plan_id"], "old-plan")
        self.assertEqual(subscription.raw_data["quantity"], 2)

    def test_serialization_reflects_mutated_nested_models(self):
        from chargebee.models.subscription import SubscriptionResponse

        source = {
            "id": "sub-1",
            "shipping_address": {"city": "Old City", "country": "US"},
            "subscription_items": [
                {"item_price_id": "price-1", "quantity": 1},
            ],
            "custom_field": {"source": "example"},
        }
        subscription = SubscriptionResponse.construct(source)
        subscription.shipping_address.city = "New City"
        subscription.subscription_items[0].quantity = 3

        self.assertEqual(
            json.loads(str(subscription)),
            {
                "id": "sub-1",
                "shipping_address": {"city": "New City", "country": "US"},
                "subscription_items": [
                    {"item_price_id": "price-1", "quantity": 3},
                ],
                "custom_field": {"source": "example"},
            },
        )
        self.assertEqual(source["shipping_address"]["city"], "Old City")
        self.assertEqual(source["subscription_items"][0]["quantity"], 1)

    def test_serialization_preserves_unhydrated_raw_data(self):
        from chargebee.models.subscription import SubscriptionResponse

        source = {"id": "sub-1", "plan_id": "old-plan"}
        subscription = SubscriptionResponse(source)
        self.assertEqual(json.loads(str(subscription)), source)

    def test_serialization_preserves_fields_at_hydration_depth_limit(self):
        from chargebee.models.subscription import SubscriptionResponse

        source = {"id": "sub-1", "plan_id": "old-plan"}
        subscription = SubscriptionResponse.construct(source, depth=10)
        self.assertEqual(json.loads(str(subscription)), source)

    def test_serialization_preserves_unchanged_fields_and_explicit_null(self):
        from chargebee.models.subscription import SubscriptionResponse

        source = {"id": "sub-1", "plan_id": "old-plan", "quantity": 1}
        subscription = SubscriptionResponse.construct(source)
        self.assertEqual(json.loads(str(subscription)), source)
        subscription.plan_id = None
        self.assertEqual(
            subscription.to_dict(), {"id": "sub-1", "plan_id": None, "quantity": 1}
        )

    @patch("httpx.Client")
    def test_sync_list(self, mock_client_class):
        mock_client, mock_response = make_mock_client(
            text=json.dumps({"list": [customer]})
        )
        mock_client.request.return_value = mock_response
        mock_client_class.return_value.__enter__.return_value = mock_client

        from chargebee import Chargebee, Filters
        from chargebee.models.customer import CustomerResponse

        client = Chargebee(api_key="key", site="test_site")
        response = client.Customer.list(
            client.Customer.ListParams(email=Filters.StringFilter(STARTS_WITH="john"))
        )

        self.assertEqual(response.http_status_code, 200)
        self.assertIsInstance(response.list, list)
        self.assertEqual(len(response.list), 1)
        self.assertIsInstance(response.list[0].customer, CustomerResponse)
        self.assertEqual(response.list[0].customer.id, "customer-1")

    @patch("httpx.AsyncClient")
    def test_async_list(self, mock_client_class):
        mock_client, mock_response = make_mock_client(
            text=json.dumps({"list": [customer]}), is_async=True
        )
        mock_client.request.return_value = mock_response
        mock_client_class.return_value.__aenter__.return_value = mock_client

        from chargebee import Chargebee, Filters
        from chargebee.models.customer import CustomerResponse

        async def send_request():
            client = Chargebee(api_key="key", site="test_site", use_async_client=True)
            return await client.Customer.list(
                client.Customer.ListParams(
                    email=Filters.StringFilter(STARTS_WITH="john")
                )
            )

        response = asyncio.run(send_request())

        self.assertEqual(response.http_status_code, 200)
        self.assertIsInstance(response.list, list)
        self.assertEqual(len(response.list), 1)
        self.assertIsInstance(response.list[0].customer, CustomerResponse)
        self.assertEqual(response.list[0].customer.id, "customer-1")
