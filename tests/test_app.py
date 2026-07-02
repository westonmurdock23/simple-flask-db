import pytest
import sys
from pathlib import Path

# Add parent directory to path so src module can be imported
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.app import app
import sqlite3
import logging

logging.basicConfig(level=logging.INFO)


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Sales API is running' in response.data


def test_get_all_sales(client):
    response = client.get('/sales')
    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_get_sales_by_date(client):
    response = client.get('/sales/2026-02-20')
    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_get_revenue(client):
    response = client.get('/revenue')
    assert response.status_code == 200
    assert 'total_revenue' in response.json


def test_add_sale(client):
    new_sale = {
        'product': 'Monitor',
        'amount': 300,
        'date': '2026-02-22'
    }
    response = client.post('/sales', json=new_sale)
    assert response.status_code == 200
    assert 'Sale added successfully' in response.json['message']


def test_add_sale_requires_json_fields(client):
    response = client.post('/sales', json={'product': 'Monitor'})

    assert response.status_code == 400
    assert response.json['error'] == 'Missing required fields: amount, date'


def test_add_sale_rejects_non_numeric_amount(client):
    response = client.post(
        '/sales',
        json={
            'product': 'Monitor',
            'amount': 'free',
            'date': '2026-02-22',
        },
    )

    assert response.status_code == 400
    assert response.json['error'] == 'amount must be numeric'
