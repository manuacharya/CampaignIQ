import unittest
import json
import pandas as pd

from unittest.mock import patch
from fastapi.testclient import TestClient

from backend.main import app
from backend.predictor import model


class TestCampaignIQ(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.client = TestClient(app)

        cls.df = pd.read_csv(
            "data/digital_marketing_campaign_dataset.csv"
        )

        features = cls.df[
            model.feature_names_in_
        ].head(5)

        cls.records = json.loads(
            features.to_json(orient="records")
        )

        cls.sample = cls.records[0]

        cls.customer_id = int(
            cls.df["CustomerID"].iloc[0]
        )


    @classmethod
    def tearDownClass(cls):

        cls.client.close()


    def test_home(self):

        response = self.client.get("/")

        self.assertEqual(
            response.status_code, 200
        )


    def test_health(self):

        response = self.client.get("/health")

        self.assertEqual(
            response.status_code, 200
        )

        self.assertEqual(
            response.json()["status"],
            "healthy"
        )


    def test_individual_prediction(self):

        response = self.client.post(
            "/predict",
            json=self.sample
        )

        self.assertEqual(
            response.status_code, 200
        )

        result = response.json()

        self.assertIn(
            result["prediction"],
            [0, 1]
        )

        self.assertGreaterEqual(
            result["conversion_probability"], 0
        )

        self.assertLessEqual(
            result["conversion_probability"], 1
        )


    def test_invalid_prediction_input(self):

        invalid = self.sample.copy()

        invalid["ClickThroughRate"] = 1.5

        response = self.client.post(
            "/predict",
            json=invalid
        )

        self.assertEqual(
            response.status_code, 422
        )


    def test_missing_prediction_feature(self):

        invalid = self.sample.copy()

        invalid.pop("Age")

        response = self.client.post(
            "/predict",
            json=invalid
        )

        self.assertEqual(
            response.status_code, 422
        )


    def test_batch_prediction(self):

        response = self.client.post(
            "/predict-batch",
            json={"records": self.records}
        )

        self.assertEqual(
            response.status_code, 200
        )

        result = response.json()

        self.assertEqual(
            result["count"], 5
        )

        self.assertEqual(
            len(result["predictions"]), 5
        )


    def test_empty_batch(self):

        response = self.client.post(
            "/predict-batch",
            json={"records": []}
        )

        self.assertEqual(
            response.status_code, 422
        )


    def test_batch_consistency(self):

        individual = self.client.post(
            "/predict",
            json=self.sample
        )

        batch = self.client.post(
            "/predict-batch",
            json={"records": [self.sample]}
        )

        self.assertEqual(
            individual.status_code, 200
        )

        self.assertEqual(
            batch.status_code, 200
        )

        self.assertEqual(
            individual.json(),
            batch.json()["predictions"][0]
        )


    def test_prediction_explanation(self):

        response = self.client.get(
            f"/explain/{self.customer_id}"
        )

        self.assertEqual(
            response.status_code, 200
        )

        result = response.json()

        self.assertGreater(
            len(result["contributions"]), 0
        )


    def test_unknown_customer(self):

        response = self.client.get(
            "/explain/-1"
        )

        self.assertEqual(
            response.status_code, 404
        )


    def test_chat_endpoint(self):

        mock_result = {
            "answer": "CampaignIQ test response.",
            "tools_used": [
                "get_dataset_overview"
            ]
        }

        with patch(
            "ai.assistant.ask_assistant",
            return_value=mock_result
        ):

            response = self.client.post(
                "/chat",
                json={
                    "messages": [
                        {
                            "role": "user",
                            "content": (
                                "Summarize the dataset."
                            )
                        }
                    ]
                }
            )

        self.assertEqual(
            response.status_code, 200
        )

        self.assertEqual(
            response.json(),
            mock_result
        )


    def test_empty_chat(self):

        response = self.client.post(
            "/chat",
            json={"messages": []}
        )

        self.assertEqual(
            response.status_code, 422
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)