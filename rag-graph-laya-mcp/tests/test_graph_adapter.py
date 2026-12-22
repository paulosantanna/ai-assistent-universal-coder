"""Contract of the Graphiti adapter against the installed library signatures (no live Neo4j)."""
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, create_autospec

from graphiti_core import Graphiti
from graphiti_core.driver.operations import episode_node_ops
from graphiti_core.errors import NodeNotFoundError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.providers import Graph

CHUNK = "0123456789abcdef0123456789abcdef"


def adapter():
    graph = Graph(SimpleNamespace())
    client = create_autospec(Graphiti, instance=True)
    client.driver = SimpleNamespace(
        episode_node_ops=create_autospec(episode_node_ops.EpisodeNodeOperations, instance=True))
    client.add_episode.return_value = SimpleNamespace(episode=SimpleNamespace(uuid="e"), nodes=[], edges=[])
    graph.client = client
    return graph, client


async def test_new_chunk_saves_source_episode_before_extraction(monkeypatch):
    graph, client = adapter()
    lookup = AsyncMock(side_effect=NodeNotFoundError("missing"))
    monkeypatch.setattr(episode_node_ops, "get_episode_by_uuid", lookup)
    assert await graph.add(CHUNK, "text", {"url": "https://example.test"}) == ("e", [], [])
    assert lookup.await_args.kwargs == {"group_id": "rgl-domain"}
    client.driver.episode_node_ops.save.assert_awaited_once()
    assert client.add_episode.await_args.kwargs["group_id"] == "rgl-domain"


async def test_remove_is_scoped_to_the_domain_group():
    graph, client = adapter()
    await graph.remove(["a"])
    client.remove_episode.assert_awaited_once_with("a", group_id="rgl-domain")
