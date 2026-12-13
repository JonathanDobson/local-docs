import pytest


@pytest.mark.milvus
def test_milvus_server_fixture(milvus_server):
    port, client = milvus_server
    assert port not in (19530, 19541) and not 19600 <= port < 19700
    assert client.list_collections() == []
