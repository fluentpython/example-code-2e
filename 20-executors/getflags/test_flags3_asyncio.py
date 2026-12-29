import asyncio
from collections import Counter
from unittest.mock import patch

import httpx

from flags3_asyncio import DownloadStatus, supervisor


def test_success_after_download_error():
    request = httpx.Request('GET', 'https://example.org/aa/aa.gif')
    responses = [
        httpx.ConnectError('offline', request=request),
        DownloadStatus.OK,
        DownloadStatus.NOT_FOUND,
    ]
    # Await the coroutines in a fixed order, without making HTTP requests.
    with patch('flags3_asyncio.download_one', side_effect=responses), \
            patch('flags3_asyncio.asyncio.as_completed', side_effect=iter):
        counts = asyncio.run(supervisor(['AA', 'BB', 'CC'], '', True, 1))

    assert counts == Counter({DownloadStatus.ERROR: 1,
                              DownloadStatus.OK: 1,
                              DownloadStatus.NOT_FOUND: 1})
