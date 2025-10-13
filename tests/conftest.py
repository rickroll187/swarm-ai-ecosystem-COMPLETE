"""Pytest configuration"""
import pytest

@pytest.fixture
def sample_data():
    return {"text": "test", "label": 0}
