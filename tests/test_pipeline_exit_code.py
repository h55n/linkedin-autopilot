"""A run that sends no brief must exit non-zero: green and empty is what hid a dead pipeline."""
import pytest
from unittest.mock import patch, AsyncMock


@pytest.mark.asyncio
@patch("scripts.run_pipeline.send_message", new_callable=AsyncMock)
@patch("scripts.run_pipeline.scrape_all", return_value=[])
@patch("scripts.run_pipeline.read_state", return_value={"date": "1970-01-01", "status": "idle"})
@patch("scripts.run_pipeline.update_state")
async def test_no_stories_exits_non_zero(mock_update, mock_state, mock_scrape, mock_send):
    from scripts.run_pipeline import run_pipeline_logic

    assert await run_pipeline_logic() == 1
    mock_update.assert_any_call(status="failed")


@pytest.mark.asyncio
@patch("scripts.run_pipeline.send_message", new_callable=AsyncMock)
@patch("scripts.run_pipeline.scrape_all", return_value=[{"title": "x"}])
@patch("scripts.run_pipeline.rank_and_pick", return_value=[])
@patch("scripts.run_pipeline.read_state", return_value={"date": "1970-01-01", "status": "idle"})
@patch("scripts.run_pipeline.update_state")
async def test_no_picks_exits_non_zero(mock_update, mock_state, mock_rank, mock_scrape, mock_send):
    from scripts.run_pipeline import run_pipeline_logic

    assert await run_pipeline_logic() == 1


@pytest.mark.asyncio
@patch("scripts.run_pipeline.send_message", new_callable=AsyncMock)
@patch("scripts.run_pipeline.scrape_all", side_effect=RuntimeError("boom"))
@patch("scripts.run_pipeline.read_state", return_value={"date": "1970-01-01", "status": "idle"})
@patch("scripts.run_pipeline.update_state")
async def test_a_raised_failure_exits_non_zero(mock_update, mock_state, mock_scrape, mock_send):
    from scripts.run_pipeline import run_pipeline_logic

    assert await run_pipeline_logic() == 1
    mock_update.assert_any_call(status="failed")
