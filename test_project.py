"""Run with python -m unittest -v. No extra testing package needed."""
import unittest
from unittest.mock import patch

from app import app, calculate_scaling
from train_model import train_model


class AutoscalingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = train_model()
        cls.client = app.test_client()

    def test_prediction_examples(self):
        for current, predicted in [(0, 20), (50, 80), (100, 140), (200, 260), (500, 620), (1000, 1220)]:
            with self.subTest(current=current):
                self.assertEqual(calculate_scaling(current, self.model)['predicted'], predicted)

    def test_required_servers(self):
        for current, servers in [(0, 1), (50, 1), (100, 2), (200, 3), (500, 7), (1000, 13)]:
            with self.subTest(current=current):
                self.assertEqual(calculate_scaling(current, self.model)['servers'], servers)

    def test_current_simulated_cpu(self):
        self.assertEqual(calculate_scaling(0, self.model)['cpu'], 0.0)
        self.assertEqual(calculate_scaling(200, self.model)['cpu'], 66.7)
        self.assertEqual(calculate_scaling(500, self.model)['cpu'], 71.4)

    def test_reject_invalid_inputs(self):
        for value in [-1, 1_000_001, 1.5, True]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                calculate_scaling(value, self.model)

    def test_capacity_covers_forecast(self):
        for value in range(0, 1001):
            result = calculate_scaling(value, self.model)
            self.assertGreaterEqual(result['capacity'], result['predicted'])
            self.assertGreaterEqual(result['servers'], 1)
            self.assertGreaterEqual(result['headroom'], 0)

    def test_valid_form(self):
        response = self.client.post('/', data={'requests': '200'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'id="predicted-value">260', response.data)
        self.assertIn(b'id="servers-value">3', response.data)

    def test_bad_form(self):
        for value in ['', '-2', '1.5', 'hello', '1000001', '1e3', '<script>']:
            with self.subTest(value=value):
                self.assertEqual(self.client.post('/', data={'requests': value}).status_code, 400)

    def test_missing_model_has_recovery_message(self):
        with patch('app.load_model', side_effect=FileNotFoundError):
            response = self.client.get('/')
            self.assertEqual(response.status_code, 503)
            self.assertIn(b'python train_model.py', response.data)


if __name__ == '__main__':
    unittest.main()
