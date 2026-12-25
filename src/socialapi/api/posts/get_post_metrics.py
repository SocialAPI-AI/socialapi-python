from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.metrics_response_wrapper import MetricsResponseWrapper
from ...types import UNSET, Response, Unset


def _get_kwargs(
    post_id: str,
    *,
    private_metrics: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["private_metrics"] = private_metrics

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/posts/{post_id}/metrics".format(
            post_id=quote(str(post_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MetricsResponseWrapper | None:
    if response.status_code == 200:
        response_200 = MetricsResponseWrapper.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | MetricsResponseWrapper]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    post_id: str,
    *,
    client: AuthenticatedClient,
    private_metrics: bool | Unset = UNSET,
) -> Response[ErrorResponse | MetricsResponseWrapper]:
    """Get post metrics

     Fetches engagement metrics from platform APIs for a published post. Accepts the SocialAPI.ai post ID
    or a platform post ID.
    Instagram targets add views, reach and interactions, plus follows, profile visits and profile
    actions on feed posts, and watch time, skip rate and crossposted views on Reels. A metric the
    platform does not report for a post is omitted. If an Instagram target returns none of them,
    reconnect the account to grant the insights permission.
    X targets add views and reposts, and video_views for a video. With private_metrics=true they also
    add profile_visits, interactions and link_clicks, plus total_watch_time_ms for a video. X gives
    these only for the connected account's own posts of the last 29 days and bills one more post read
    ($0.005) to your X app. If X refuses the read, the target has an error next to its other metrics.
    For X targets, X bills your X developer app $0.005 per post read, or $0.001 when the connected X
    account also owns that app, and can also bill $0.010 for the author
    (https://docs.x.com/x-api/getting-started/pricing). One call can read more than one post.

    Args:
        post_id (str):
        private_metrics (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MetricsResponseWrapper]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
        private_metrics=private_metrics,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    post_id: str,
    *,
    client: AuthenticatedClient,
    private_metrics: bool | Unset = UNSET,
) -> ErrorResponse | MetricsResponseWrapper | None:
    """Get post metrics

     Fetches engagement metrics from platform APIs for a published post. Accepts the SocialAPI.ai post ID
    or a platform post ID.
    Instagram targets add views, reach and interactions, plus follows, profile visits and profile
    actions on feed posts, and watch time, skip rate and crossposted views on Reels. A metric the
    platform does not report for a post is omitted. If an Instagram target returns none of them,
    reconnect the account to grant the insights permission.
    X targets add views and reposts, and video_views for a video. With private_metrics=true they also
    add profile_visits, interactions and link_clicks, plus total_watch_time_ms for a video. X gives
    these only for the connected account's own posts of the last 29 days and bills one more post read
    ($0.005) to your X app. If X refuses the read, the target has an error next to its other metrics.
    For X targets, X bills your X developer app $0.005 per post read, or $0.001 when the connected X
    account also owns that app, and can also bill $0.010 for the author
    (https://docs.x.com/x-api/getting-started/pricing). One call can read more than one post.

    Args:
        post_id (str):
        private_metrics (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MetricsResponseWrapper
    """

    return sync_detailed(
        post_id=post_id,
        client=client,
        private_metrics=private_metrics,
    ).parsed


async def asyncio_detailed(
    post_id: str,
    *,
    client: AuthenticatedClient,
    private_metrics: bool | Unset = UNSET,
) -> Response[ErrorResponse | MetricsResponseWrapper]:
    """Get post metrics

     Fetches engagement metrics from platform APIs for a published post. Accepts the SocialAPI.ai post ID
    or a platform post ID.
    Instagram targets add views, reach and interactions, plus follows, profile visits and profile
    actions on feed posts, and watch time, skip rate and crossposted views on Reels. A metric the
    platform does not report for a post is omitted. If an Instagram target returns none of them,
    reconnect the account to grant the insights permission.
    X targets add views and reposts, and video_views for a video. With private_metrics=true they also
    add profile_visits, interactions and link_clicks, plus total_watch_time_ms for a video. X gives
    these only for the connected account's own posts of the last 29 days and bills one more post read
    ($0.005) to your X app. If X refuses the read, the target has an error next to its other metrics.
    For X targets, X bills your X developer app $0.005 per post read, or $0.001 when the connected X
    account also owns that app, and can also bill $0.010 for the author
    (https://docs.x.com/x-api/getting-started/pricing). One call can read more than one post.

    Args:
        post_id (str):
        private_metrics (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MetricsResponseWrapper]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
        private_metrics=private_metrics,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    post_id: str,
    *,
    client: AuthenticatedClient,
    private_metrics: bool | Unset = UNSET,
) -> ErrorResponse | MetricsResponseWrapper | None:
    """Get post metrics

     Fetches engagement metrics from platform APIs for a published post. Accepts the SocialAPI.ai post ID
    or a platform post ID.
    Instagram targets add views, reach and interactions, plus follows, profile visits and profile
    actions on feed posts, and watch time, skip rate and crossposted views on Reels. A metric the
    platform does not report for a post is omitted. If an Instagram target returns none of them,
    reconnect the account to grant the insights permission.
    X targets add views and reposts, and video_views for a video. With private_metrics=true they also
    add profile_visits, interactions and link_clicks, plus total_watch_time_ms for a video. X gives
    these only for the connected account's own posts of the last 29 days and bills one more post read
    ($0.005) to your X app. If X refuses the read, the target has an error next to its other metrics.
    For X targets, X bills your X developer app $0.005 per post read, or $0.001 when the connected X
    account also owns that app, and can also bill $0.010 for the author
    (https://docs.x.com/x-api/getting-started/pricing). One call can read more than one post.

    Args:
        post_id (str):
        private_metrics (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MetricsResponseWrapper
    """

    return (
        await asyncio_detailed(
            post_id=post_id,
            client=client,
            private_metrics=private_metrics,
        )
    ).parsed
