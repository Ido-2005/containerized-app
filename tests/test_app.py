from moto import mock_aws


@mock_aws
def test_home():
    from app import app

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Running EC2 Instances" in response.data