import unittest
from unittest.mock import patch

from pubsub_publisher.ui_main import _architecture_label
from pubsub_publisher.validators import normalize_attribute_rows, validate_required_fields


class TestValidation(unittest.TestCase):
    def test_required_fields(self) -> None:
        with self.assertRaises(ValueError):
            validate_required_fields("", "topic", "message")
        with self.assertRaises(ValueError):
            validate_required_fields("project", "", "message")
        with self.assertRaises(ValueError):
            validate_required_fields("project", "topic", "")

    def test_normalize_attributes(self) -> None:
        rows = (
            ("key1", "value1"),
            ("", ""),
            ("key2", "value2"),
        )
        result = normalize_attribute_rows(rows)
        self.assertEqual(result, {"key1": "value1", "key2": "value2"})

    def test_duplicate_attributes(self) -> None:
        rows = (("key", "v1"), ("key", "v2"))
        with self.assertRaises(ValueError):
            normalize_attribute_rows(rows)

    @patch("pubsub_publisher.ui_main.platform.machine", return_value="arm64")
    def test_apple_silicon_architecture_label(self, _mock_machine) -> None:
        self.assertEqual(_architecture_label(), "Apple Silicon")

    @patch("pubsub_publisher.ui_main.platform.machine", return_value="x86_64")
    def test_intel_architecture_label(self, _mock_machine) -> None:
        self.assertEqual(_architecture_label(), "Intel")


if __name__ == "__main__":
    unittest.main()
