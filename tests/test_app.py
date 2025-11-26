import io
import json
import os
import pytest
from unittest.mock import patch

import app.app as app_module

@pytest.fixture
def client():
    app = app_module.app
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_healthz(client):
    res = client.get('/healthz')
    assert res.status_code == 200
    assert res.json['status'] == 'ok'


def test_readyz(client):
    res = client.get('/readyz')
    # readyz may return 200 or 503 depending on model warmup; ensure keys exist
    assert 'ready' in res.json


@patch('app.app.requests.post')
def test_ai_chat_mock(mock_post, client):
    # Mock the OpenRouter response
    mock_post.return_value.status_code = 200
    mock_post.return_value.json.return_value = {
        'choices': [{'message': {'content': 'Hello farmer!'}}]
    }
    res = client.post('/ai-chat', json={'message': 'hello', 'lang': 'en'})
    assert res.status_code == 200
    assert res.json['response'] == 'Hello farmer!'


@patch('app.app.model')
def test_predict_mock(model_mock, client):
    # Prepare a tiny valid image (1x1 PNG)
    img = io.BytesIO()
    from PIL import Image
    Image.new('RGB', (150, 150), color=(73, 109, 137)).save(img, format='PNG')
    img.seek(0)

    # Mock model output: return numpy array-like object
    import numpy as np
    fake_out = np.zeros((1, len(app_module.class_labels)))
    fake_out[0, 0] = 0.9
    model_mock.return_value = fake_out

    data = {
        'image': (img, 'test.png')
    }
    res = client.post('/predict', content_type='multipart/form-data', data=data)
    assert res.status_code == 200
    assert 'class' in res.json
    assert 'confidence' in res.json
