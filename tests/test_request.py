import unittest
from unittest.mock import Mock, patch

from chargebee.request import lowercase_keys, send


def _run_without_telemetry(*args):
    run_http = args[7]
    return run_http({})


class LowercaseKeysTest(unittest.TestCase):
    def test_lowercases_param_names(self):
        params = {"First_Name": "John", "Billing_Address": {"City": "Walnut"}}

        self.assertEqual(
            {"first_name": "John", "billing_address": {"city": "Walnut"}},
            lowercase_keys(params),
        )

    def test_keeps_custom_field_names(self):
        self.assertEqual(
            {"cf_Plan_Tier": "gold"}, lowercase_keys({"cf_Plan_Tier": "gold"})
        )

    def test_keeps_keys_inside_json_params(self):
        params = {
            "id": "cust_1",
            "meta_data": {"accountManager": "Jane", "Region": {"EU": True}},
        }

        result = lowercase_keys(params, {"meta_data": 0})

        self.assertEqual(
            {"accountManager": "Jane", "Region": {"EU": True}}, result["meta_data"]
        )

    def test_keeps_keys_inside_nested_json_params(self):
        params = {
            "Events": [
                {"Usage_Timestamp": 1, "properties": {"GPU_Type": "A100"}},
                {"Usage_Timestamp": 2, "properties": {"GPU_Type": "H100"}},
            ]
        }

        result = lowercase_keys(params, {"properties": 1})

        self.assertEqual(
            {
                "events": [
                    {"usage_timestamp": 1, "properties": {"GPU_Type": "A100"}},
                    {"usage_timestamp": 2, "properties": {"GPU_Type": "H100"}},
                ]
            },
            result,
        )

    def test_lowercases_json_param_name_at_other_levels(self):
        params = {"Card": {"Meta_Data": {"Key": "v"}}}

        self.assertEqual(
            {"card": {"meta_data": {"key": "v"}}},
            lowercase_keys(params, {"meta_data": 0}),
        )


@patch("chargebee.request.Response")
@patch("chargebee.request.execute_sync", side_effect=_run_without_telemetry)
@patch("chargebee.request.http_request.request", return_value=({}, {}, 200))
class SendParamCaseTest(unittest.TestCase):
    def _send(self, params, jsonKeys, isJsonRequest=False):
        env = Mock(use_async_client=False)
        send(
            "post", "/customers", env, params, None, None, None, isJsonRequest, jsonKeys
        )

    def test_form_request_keeps_meta_data_keys(self, http_request, *_):
        self._send(
            {"First_Name": "John", "meta_data": {"accountManager": "Jane"}},
            {"meta_data": 0},
        )

        sent = http_request.call_args.kwargs["params"]
        self.assertEqual("John", sent["first_name"])
        self.assertEqual({"accountManager": "Jane"}, sent["meta_data"])

    def test_json_request_keeps_properties_keys(self, http_request, *_):
        self._send(
            {"subscription_id": "sub_1", "properties": {"GPU_Type": "A100"}},
            {"properties": 0},
            isJsonRequest=True,
        )

        sent = http_request.call_args.kwargs["params"]
        self.assertEqual({"GPU_Type": "A100"}, sent["properties"])


if __name__ == "__main__":
    unittest.main()
