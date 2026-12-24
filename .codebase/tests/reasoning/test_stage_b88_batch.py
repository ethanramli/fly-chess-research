import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts/reasoning'))
import stage_b88_batch as batch


def test_waits_until_enough_ram_is_free(capsys):
    left, naps = [2.5, 2.5, 2.9, 4.2], []
    batch.wait_for_ram(4, free=lambda: left.pop(0), sleep=naps.append)
    assert naps == [30] and 'waiting for 4 GB' in capsys.readouterr().out


def test_goes_on_at_once_when_ram_is_free(capsys):
    batch.wait_for_ram(4, free=lambda: 4.0, sleep=lambda s: pytest.fail('slept'))
    assert capsys.readouterr().out == ''


@pytest.mark.skipif(sys.platform != 'win32', reason='reads Windows memory')
def test_free_ram_is_plausible():
    psutil = pytest.importorskip('psutil')
    assert abs(batch.free_gb() - psutil.virtual_memory().available / 2**30) < 0.5
